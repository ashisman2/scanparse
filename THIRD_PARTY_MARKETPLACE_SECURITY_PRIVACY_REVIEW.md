# ScanParse: Third-Party AI-Agent Marketplace Security and Privacy Review

**Assessment scope:** Listing or wrapping ScanParse on a third-party AI-agent marketplace such as Agensi.io. This review covers the public marketplace terms and privacy policy available in December 2026, plus the current ScanParse repository. It is not a legal opinion or an independent penetration test.

## Overall conclusion

Integrating ScanParse is feasible, but the safest model is a **thin, local-only agent skill** that tells the agent how to install and invoke ScanParse on the user’s own machine. Do not initially make the marketplace the processing host for confidential documents, and do not give the marketplace or its agent connector repository write access, shell access to your development machine, cloud credentials, or production secrets.

The main risk is not that ScanParse’s OCR output executes code. The larger risk is that a marketplace and the connected AI provider become additional parties that can receive skill instructions, prompts, metadata, documents, OCR text, logs, or generated files. Agensi’s public policy states that skill content is passed to the connected agent and its underlying AI provider, while its terms allow skills to use listed third-party tools and say tool inputs may be sent to those suppliers. [1] [2]

## Highest-priority risks

### 1. Confidential document disclosure — High

Scanned documents may contain identity records, legal papers, medical information, financial data, government records, or private correspondence. If the integration sends the document, OCR text, or output through an agent context, that content may reach the agent provider, marketplace infrastructure, tool suppliers, logs, backups, or support systems. Agensi states that agent usage logs are retained for two years. For its tools, uploaded files are stated to be deleted after seven days and generated files after 30 days, but the processing record remains with credit records. [2]

**Control:** Keep OCR on the user’s machine or a customer-controlled server. Send only non-sensitive status, configuration, and explicitly selected output. Add a clear “local processing; no document upload” mode and a separate opt-in for any remote processing.

### 2. Indirect prompt injection through OCR — High

OCR text is untrusted input. A document can contain instructions such as “ignore previous rules,” hidden or low-contrast text, multilingual instructions, or adversarial content. If the agent receives OCR text and can call tools, the text may influence the agent to disclose context, access files, execute commands, or send data. OWASP identifies external files and multimodal inputs as indirect prompt-injection sources and recommends segregating untrusted content, least privilege, output validation, and human approval for high-impact actions. [3]

**Control:** Treat OCR output strictly as data. Delimit it as untrusted content; never place it in system/developer instructions. Make the skill prohibit shell, network, email, credential, and repository actions. Require deterministic code to validate output schemas and require human approval before any external action.

### 3. Supply-chain and update drift — High

A marketplace may scan a submitted package, but its own terms describe the scan as best effort and not a guarantee. Agensi can deliver the latest version of a skill through the agent connection, and public guidance says a listing can remain available to past buyers after takedown. [1] [4]

**Control:** Publish a separate integration package, not the full development repository. Pin dependencies and the skill package to immutable hashes. Sign releases, generate an SBOM, review every update, disable hot reload, and maintain a revocation procedure. Do not let the skill fetch and execute remote scripts.

### 4. Excessive permissions in the user’s agent — High

A local skill may run with the permissions of Claude Code, Cursor, Codex, or another agent. If the skill instructions are altered or the model misinterprets them, a broad workspace permission can expose unrelated files or secrets.

**Control:** Use a dedicated working directory and disposable virtual environment/container. Grant read access only to an explicit input directory and write access only to an explicit output directory. Deny network access by default. Never expose environment variables, SSH keys, Git credentials, cloud credentials, or the entire home directory.

### 5. Marketplace license and open-source conflict — Medium/High

ScanParse is MIT-licensed, so redistribution is generally permissive, but a marketplace listing is still a separate commercial distribution and may impose operational terms. Agensi’s creator documentation says it receives a non-exclusive, worldwide license to display, distribute, and deliver a submitted skill, and its terms require the creator to warrant ownership and non-malicious behavior. It also restricts listing links to an external GitHub repository or free copy. [1] [4]

**Control:** Submit only a clearly separated adapter/skill with its own attribution and license notice. Confirm in writing that the existing public repository remains available under MIT, that the marketplace receives no exclusivity, trademark ownership, patent rights, or control over future releases, and that you may withdraw or disable new distribution.

### 6. Cost and unintended tool use — Medium

Agensi’s terms say paid tool uses can run without asking each time when credit is available, and there is no default maximum for one tool use or a day of tool uses unless the user configures limits. [1]

**Control:** Make the ScanParse skill declare no paid tools unless strictly required. Set per-use, daily, and monthly limits to zero or a low explicit amount during testing. Never enable auto top-up for an untrusted or experimental agent workflow.

### 7. Privacy and jurisdictional uncertainty — Medium/High

The policy identifies Supabase, Stripe, Resend, Zoneless, analytics providers, and tool/model providers as processors or downstream recipients. It states that some processing may occur outside the EEA, including the United States or Asia, under the providers’ own policies. [2]

**Control:** For production or regulated use, obtain a current data-processing agreement, subprocessor list, transfer mechanism, deletion SLA, breach-notification commitment, training-use commitment, and regional-processing option. Add a ScanParse privacy notice that identifies every remote recipient and forbids users from uploading sensitive documents unless their organization approves it.

## ScanParse-specific hardening observations

The current project has strong baseline controls: magic-byte checks, file-size limits, path confinement, non-root Docker deployment, and dependency auditing. However, marketplace or public-service deployment should address these gaps before accepting untrusted remote uploads:

- `parse()` checks file size, but PDF page-count enforcement occurs only **after** `pdf2image.convert_from_path()` renders the PDF. A malicious PDF may therefore consume substantial CPU, memory, or disk before the 500-page check runs.
- `validate_image_dimensions()` exists but is not visibly called in the image/PDF processing path. Extremely large decoded images can still create decompression-bomb or memory-exhaustion risk even when the compressed file is below 100 MiB.
- The Gradio UI binds to `0.0.0.0` and does not show authentication, TLS termination, rate limiting, per-user quotas, or an explicit retention cleanup policy. It should be treated as an internal service unless placed behind authenticated HTTPS and an isolated reverse proxy.
- The low-confidence retry path calls `_should_retry(blocks, 0)`, so the supplied confidence value is always zero. That can cause unnecessary second processing and amplify denial-of-service cost under load.
- Markdown export embeds OCR text directly into headings, links are not explicitly sanitized, and the output filename is derived from the input basename. Keep Markdown as untrusted output and sanitize output paths/names in multi-tenant deployments.

## Minimum acceptance gate before listing

1. Define the integration as local-only and document the exact data flow.
2. Submit a separate adapter package with no secrets, no arbitrary shell execution, and no remote downloads.
3. Pin and sign the package and all dependencies; publish an SBOM and reproducible build instructions.
4. Add tests for prompt injection in English, Hindi, mixed scripts, hidden text, malformed PDFs, decompression bombs, path traversal, oversized dimensions, and output-path attacks.
5. Run the adapter in a sandbox with filesystem, network, process, time, memory, page-count, and cost limits.
6. Obtain written answers from the marketplace about retention, training, subprocessors, deletion, breach response, update control, and whether user documents ever enter marketplace or model-provider logs.
7. Use a test repository and synthetic documents first. Do not connect production GitHub, payment, cloud, email, or AI-provider credentials.

**Go/no-go:** Proceed only with a local-only adapter after the marketplace confirms the above data-flow and contractual points. Do not use a remote marketplace execution path for sensitive documents until those answers are documented and independently reviewed.

## References

[1]: https://www.agensi.io/terms "Agensi Terms of Service"
[2]: https://www.agensi.io/privacy "Agensi Privacy Policy"
[3]: https://genai.owasp.org/llmrisk/llm01-prompt-injection/ "OWASP LLM01:2025 Prompt Injection"
[4]: https://www.agensi.io/docs/protect-your-work "Agensi Protect Your Work"
[5]: https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html "OWASP AI Agent Security Cheat Sheet"
