import fitz

docs = {
    "server_restart_sop.pdf": [
        "CloudSwift Technologies - Server Restart Runbook\n\n"
        "Page 1: Pre-Restart Checks\n"
        "1. Verify active customer traffic and scheduled maintenance windows.\n"
        "2. Check CPU, memory, and disk utilization on target nodes.\n"
        "3. Notify the on-call engineering channel before stopping services.\n"
        "4. Confirm recent automated snapshots or backups are healthy.\n"
        "5. Drain active connections from the load balancer gracefully.",
        "CloudSwift Technologies - Server Restart Runbook\n\n"
        "Page 2: Execution and Post-Restart Verification\n"
        "1. Drain workloads and stop application services cleanly.\n"
        "2. Reboot the target server instance and wait for health checks.\n"
        "3. Re-enable traffic on the load balancer once readiness passes.\n"
        "4. Monitor error rates, latency, and logs for 15 minutes.\n"
        "5. If health checks fail, roll back or escalate to Tier-2 SRE."
    ],
    "vpn_access_setup.pdf": [
        "CloudSwift Technologies - VPN Access Setup Guide\n\n"
        "Page 1: Eligibility and Client Installation\n"
        "1. Request VPN access through the internal IT service portal.\n"
        "2. Obtain manager approval and security compliance clearance.\n"
        "3. Download the approved WireGuard or OpenVPN client package.\n"
        "4. Ensure device disk encryption and OS firewall are enabled.",
        "CloudSwift Technologies - VPN Access Setup Guide\n\n"
        "Page 2: Profile Import, MFA, and Troubleshooting\n"
        "1. Import the provisioned configuration profile into the client.\n"
        "2. Complete multi-factor authentication (MFA) at prompt.\n"
        "3. Verify internal DNS resolution and staging subnet reachability.\n"
        "4. If connection times out, check local network firewall rules and clock sync."
    ],
    "incident_escalation_process.pdf": [
        "CloudSwift Technologies - Incident Escalation Process\n\n"
        "Page 1: Severity Classification and Triage\n"
        "1. SEV-1: Complete outage or data security incident; respond within 15 minutes.\n"
        "2. SEV-2: Major degradation affecting multiple users; respond within 30 minutes.\n"
        "3. SEV-3: Minor issue or single-customer impact; respond within 4 hours.\n"
        "4. Open an incident channel and assign an Incident Commander immediately.",
        "CloudSwift Technologies - Incident Escalation Process\n\n"
        "Page 2: Escalation Tiers and Post-Incident Review\n"
        "1. Tier-1 monitors alerts and runs initial diagnostic checklists.\n"
        "2. Tier-2 SREs investigate infrastructure, database, and network faults.\n"
        "3. Escalate to engineering leads if mitigation exceeds 30 minutes for SEV-1.\n"
        "4. Publish a blameless post-mortem within 48 hours of resolution."
    ]
}

for filename, pages in docs.items():
    pdf = fitz.open()
    for text in pages:
        page = pdf.new_page()
        page.insert_text((50, 72), text, fontsize=11)
    pdf.save(filename)
    pdf.close()

print("Created 3 multi-page PDFs successfully.")