import pymupdf

docs = {
    "CloudSwift_Incident_Escalation_Process.pdf": [
        "CloudSwift Operations Runbook - Incident Escalation Process\n\n"
        "Page 1: Severity Classification, Triage, and Initial Response\n"
        "Incidents at CloudSwift Technologies are categorized by business impact and customer urgency so engineering teams respond consistently.\n"
        "SEV-1 applies to a complete production outage, data loss, or active security breach affecting critical workloads. On-call responders must acknowledge SEV-1 alerts within 15 minutes and open a dedicated incident bridge immediately.\n"
        "SEV-2 applies to major service degradation or partial regional impairment impacting multiple customers where a workaround may exist. Responders must acknowledge within 30 minutes and provide status updates every 30 minutes.\n"
        "SEV-3 applies to minor defects, non-critical tooling issues, or single-customer anomalies with minimal operational impact. Responders triage within 4 business hours and schedule fixes in the active sprint.",
        "CloudSwift Operations Runbook - Incident Escalation Process\n\n"
        "Page 2: Escalation Tiers, Incident Commander Duties, and Post-Mortem\n"
        "Tier-1 monitoring engineers perform initial alert triage, check dashboard health, verify recent deployments, and collect baseline logs.\n"
        "Tier-2 Site Reliability Engineers (SREs) investigate Kubernetes clusters, database replication lag, load balancers, and network routing issues.\n"
        "If a SEV-1 incident is not mitigating within 30 minutes, the Incident Commander escalates to engineering management and product leads.\n"
        "After service restoration, the team conducts a blameless post-mortem within 48 hours documenting root cause, timeline, customer impact, and preventive action items."
    ],
    "CloudSwift_Server_Restart_SOP.pdf": [
        "CloudSwift Operations Runbook - Server Restart Standard Operating Procedure\n\n"
        "Page 1: Pre-Restart Validation, Notifications, and Traffic Draining\n"
        "Before restarting any production or staging server, verify whether the action aligns with an approved maintenance window or emergency change.\n"
        "Check current CPU load, memory pressure, disk space, and active background batch jobs on the target host so in-flight work is not lost.\n"
        "Post a clear notice in the #ops-alerts channel with the hostname, expected downtime window, and rollback owner.\n"
        "Confirm that recent automated backups or volume snapshots completed cleanly and drain active connections from the load balancer.",
        "CloudSwift Operations Runbook - Server Restart SOP\n\n"
        "Page 2: Restart Execution, Health Verification, and Rollback\n"
        "Stop application services cleanly in dependency order, starting with front-end workers and ending with local background agents.\n"
        "Trigger the server reboot via the cloud console or automation script and wait until system initialization and SSH/agent checks pass.\n"
        "Re-enable the node in the load balancer pool gradually and watch HTTP 5xx rates, p95 latency, and service logs for at least 15 minutes.\n"
        "If health checks fail or error spikes persist after restart, isolate the node immediately and escalate to the senior infrastructure engineer."
    ],
    "CloudSwift_VPN_Access_Setup.pdf": [
        "CloudSwift Operations Runbook - VPN Access Setup Guide\n\n"
        "Page 1: Access Request, Security Prerequisites, and Client Setup\n"
        "All engineers and interns connecting to internal CloudSwift environments must request VPN access through the IT access portal.\n"
        "Access requires line-manager approval and confirmation that endpoint full-disk encryption, screen lock, and host firewall are active.\n"
        "Download the official WireGuard or OpenVPN client from the approved internal software repository rather than third-party sites.\n"
        "Keep your client application updated to the latest security build and never share private tunnel keys or configuration files.",
        "CloudSwift Operations Runbook - VPN Access Setup Guide\n\n"
        "Page 2: Profile Import, MFA Authentication, and Troubleshooting\n"
        "Import the issued .conf or .ovpn profile into your VPN client and verify the gateway endpoint and split-tunnel routing rules.\n"
        "Connect to the tunnel and approve the Multi-Factor Authentication (MFA) prompt on your registered authenticator app.\n"
        "Test connectivity by checking internal DNS resolution and pinging or reaching the designated staging bastion or internal endpoint.\n"
        "If authentication or routing fails, verify system clock synchronization, check local firewall blocks, and inspect client connection logs."
    ],
}

for filename, pages in docs.items():
    pdf = pymupdf.open()
    for text in pages:
        page = pdf.new_page()
        page.insert_text((50, 72), text, fontsize=11)
    pdf.save(filename)
    pdf.close()

print("Updated 3 multi-page CloudSwift PDFs successfully.")