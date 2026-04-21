#!/usr/bin/env python3

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Digital Liberia Inc. - Data Deletion and Right to be Forgotten Policy</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background-color: #f5f5f5;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            box-shadow: 0 0 20px rgba(0,0,0,0.1);
            border-radius: 8px;
            padding: 40px;
        }
        
        h1 {
            color: #2c3e50;
            text-align: center;
            padding-bottom: 20px;
            border-bottom: 3px solid #3498db;
            margin-bottom: 20px;
        }
        
        h2 {
            color: #2c3e50;
            margin-top: 30px;
            margin-bottom: 15px;
            padding-left: 15px;
            border-left: 4px solid #3498db;
        }
        
        h3 {
            color: #34495e;
            margin-top: 20px;
            margin-bottom: 10px;
            padding-left: 10px;
        }
        
        p {
            margin-bottom: 15px;
        }
        
        ul, ol {
            margin-left: 30px;
            margin-bottom: 15px;
        }
        
        li {
            margin-bottom: 5px;
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }
        
        th, td {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }
        
        th {
            background-color: #3498db;
            color: white;
        }
        
        tr:nth-child(even) {
            background-color: #f2f2f2;
        }
        
        .header-info {
            text-align: center;
            margin-bottom: 30px;
            padding: 20px;
            background: #ecf0f1;
            border-radius: 8px;
        }
        
        .footer {
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #ddd;
            text-align: center;
            font-size: 14px;
            color: #7f8c8d;
        }
        
        @media (max-width: 768px) {
            .container {
                padding: 20px;
            }
            
            h1 {
                font-size: 24px;
            }
            
            h2 {
                font-size: 20px;
            }
            
            table {
                font-size: 12px;
            }
            
            th, td {
                padding: 8px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Digital Liberia Inc.</h1>
        <h2 style="text-align: center;">Data Deletion Policy and Right to be Forgotten Procedure</h2>
        
        <div class="header-info">
            <p><strong>Document Title:</strong> Digital Liberia Data Deletion and Right to be Forgotten Policy</p>
            <p><strong>Version:</strong> 1.0</p>
            <p><strong>Effective Date:</strong> December 20, 2023</p>
            <p><strong>Approved By:</strong> Executive Management, Digital Liberia Inc.</p>
            <p><strong>Applies To:</strong> All employees, contractors, partners, agents, and affiliated entities of Digital Liberia Inc.</p>
        </div>

        <h2>1. Purpose of This Deletion Policy</h2>
        <p>The purpose of this Data Deletion and Right to be Forgotten Policy is to establish comprehensive procedures, technical safeguards, and governance mechanisms for the secure and complete deletion of personal and sensitive data handled by Digital Liberia Inc.</p>
        <p>This policy is designed to:</p>
        <ul>
            <li>Honor individuals' right to request deletion of their personal data</li>
            <li>Establish clear procedures for processing deletion requests</li>
            <li>Define retention periods and deletion schedules</li>
            <li>Ensure compliance with applicable data protection laws and regulations</li>
            <li>Maintain technical capabilities for secure data destruction</li>
            <li>Balance deletion rights with legal and regulatory retention obligations</li>
            <li>Preserve audit trails while removing personal identifiers</li>
        </ul>
        <p>This policy applies to all data processed within the Digital Liberia ecosystem, including but not limited to:</p>
        <ul>
            <li>DSSN (Digital Social Security Number) identity data</li>
            <li>Biometric verification data</li>
            <li>Financial transaction data</li>
            <li>Institutional verification requests</li>
            <li>Customer and merchant account information</li>
        </ul>

        <h2>2. Scope</h2>
        <p>This deletion policy applies to:</p>
        <ul>
            <li>All individuals whose data is processed by Digital Liberia</li>
            <li>All Digital Liberia employees and contractors handling deletion requests</li>
            <li>All digital platforms and infrastructure systems</li>
            <li>All third-party vendors and integration partners</li>
            <li>All cloud and on-premise data systems</li>
        </ul>
        <p>The policy covers the following deletion scenarios:</p>
        <ul>
            <li>User-initiated account deletion requests</li>
            <li>Data subject rights requests (Right to be Forgotten)</li>
            <li>Automated deletion after retention period expiration</li>
            <li>Data correction requiring deletion of incorrect records</li>
            <li>Withdrawal of consent triggering deletion obligations</li>
        </ul>

        <h2>3. Legal Basis for Data Deletion</h2>
        <p>Digital Liberia processes deletion requests based on the following legal grounds:</p>
        
        <h3>3.1 Right to be Forgotten</h3>
        <p>Individuals have the right to request deletion of their personal data when:</p>
        <ul>
            <li>The data is no longer necessary for the original purpose</li>
            <li>Consent is withdrawn and no other legal basis exists</li>
            <li>The individual objects to processing and no overriding legitimate grounds exist</li>
            <li>The data has been unlawfully processed</li>
            <li>Deletion is required by law</li>
        </ul>
        
        <h3>3.2 Retention Period Expiration</h3>
        <p>Data shall be automatically deleted when the applicable retention period expires.</p>
        
        <h3>3.3 Withdrawal of Consent</h3>
        <p>Upon withdrawal of consent, data processing shall cease and data shall be deleted where consent was the sole legal basis.</p>
        
        <h3>3.4 Legal Obligation to Delete</h3>
        <p>Where applicable law requires deletion, Digital Liberia shall comply promptly.</p>

        <h2>4. Data Deletion Request Procedures</h2>
        
        <h3>4.1 How Individuals Can Request Deletion</h3>
        <p>Individuals may request deletion of their personal data through the following channels:</p>
        <table>
            <thead>
                <tr><th>Method</th><th>Details</th><th>Response Time</th></tr>
            </thead>
            <tbody>
                <tr><td>In-Person</td><td>Any Digital Liberia registration center</td><td>Immediate receipt</td></tr>
                <tr><td>Email</td><td>deletion@digitalliberia.com</td><td>24 hours confirmation</td></tr>
                <tr><td>Web Portal</td><td>Account settings → Request Deletion</td><td>Immediate</td></tr>
                <tr><td>Mobile App</td><td>Profile → Delete Account</td><td>Immediate</td></tr>
                <tr><td>Phone</td><td>Customer support hotline</td><td>During business hours</td></tr>
                <tr><td>Written Letter</td><td>Digital Liberia headquarters address</td><td>5 business days</td></tr>
            </tbody>
        </table>
        
        <h3>4.2 Required Information for Deletion Request</h3>
        <p>To process a deletion request, the individual must provide:</p>
        <ul>
            <li>Full legal name (as registered in DSSN)</li>
            <li>DSSN (Digital Social Security Number)</li>
            <li>Registered phone number or email address</li>
            <li>Government-issued identification for verification</li>
            <li>Written confirmation of deletion request (for email/letter)</li>
        </ul>
        
        <h3>4.3 Identity Verification Before Deletion</h3>
        <p>Digital Liberia shall verify the identity of the requester before processing any deletion request. Verification procedures include:</p>
        <ul>
            <li><strong>Standard Verification:</strong> Government ID validation, biometric verification, security questions</li>
            <li><strong>Enhanced Verification:</strong> In-person verification, two-factor authentication, supervisor approval</li>
            <li><strong>Failed Verification:</strong> Request rejected with explanation, invitation to visit registration center, appeal process provided</li>
        </ul>

        <h2>5. Deletion Process Workflow</h2>
        
        <h3>5.1 Step-by-Step Deletion Process</h3>
        <table>
            <thead><tr><th>Step</th><th>Action</th><th>Responsible Party</th><th>Timeframe</th></tr></thead>
            <tbody>
                <tr><td>1</td><td>Receive deletion request</td><td>Customer Support</td><td>Day 0</td></tr>
                <tr><td>2</td><td>Verify requester identity</td><td>Verification Team</td><td>Within 24 hours</td></tr>
                <tr><td>3</td><td>Acknowledge receipt of request</td><td>Customer Support</td><td>Within 48 hours</td></tr>
                <tr><td>4</td><td>Review legal obligations</td><td>Legal/Compliance</td><td>Within 5 business days</td></tr>
                <tr><td>5</td><td>Identify data to be deleted</td><td>Data Protection Officer</td><td>Within 5 business days</td></tr>
                <tr><td>6</td><td>Execute technical deletion</td><td>IT/Security Team</td><td>Within 10 business days</td></tr>
                <tr><td>7</td><td>Confirm deletion to requester</td><td>Customer Support</td><td>Within 15 business days</td></tr>
                <tr><td>8</td><td>Document deletion in audit log</td><td>Compliance Team</td><td>Within 15 business days</td></tr>
            </tbody>
        </table>
        
        <h3>5.2 Deletion Timeline</h3>
        <table>
            <thead><tr><th>Request Type</th><th>Processing Time</th></tr></thead>
            <tbody>
                <tr><td>Standard deletion request</td><td>15 business days</td></tr>
                <tr><td>Complex deletion request</td><td>30 business days (with notification)</td></tr>
                <tr><td>Emergency deletion (security risk)</td><td>72 hours</td></tr>
                <tr><td>Automated retention deletion</td><td>Upon expiration date</td></tr>
            </tbody>
        </table>

        <h2>6. Data Categories and Deletion Actions</h2>
        
        <h3>6.1 Complete Deletion (No Exceptions)</h3>
        <table>
            <thead><tr><th>Data Category</th><th>Deletion Method</th><th>Time to Delete</th></tr></thead>
            <tbody>
                <tr><td>Biometric references</td><td>Cryptographic erasure</td><td>Immediate</td></tr>
                <tr><td>Biometric authentication logs</td><td>Secure overwrite</td><td>Within 24 hours</td></tr>
                <tr><td>Session cookies and tokens</td><td>Automated purge</td><td>Immediate</td></tr>
                <tr><td>Temporary cache files</td><td>Automated deletion</td><td>Within 24 hours</td></tr>
                <tr><td>Verification attempt logs (failed)</td><td>Secure erase</td><td>Within 7 days</td></tr>
            </tbody>
        </table>

        <h3>6.2 Standard Deletion (Unless Legal Exception Applies)</h3>
        <table>
            <thead><tr><th>Data Category</th><th>Deletion Method</th><th>Retention if Exception</th></tr></thead>
            <tbody>
                <tr><td>Full legal name</td><td>Secure deletion</td><td>AML records (7 years)</td></tr>
                <tr><td>Date of birth</td><td>Secure deletion</td><td>Age verification (7 years)</td></tr>
                <tr><td>Residential address</td><td>Secure deletion</td><td>Tax records (7 years)</td></tr>
                <tr><td>Phone number</td><td>Secure deletion</td><td>Fraud investigation</td></tr>
                <tr><td>Email address</td><td>Secure deletion</td><td>Audit trail</td></tr>
                <tr><td>Photograph</td><td>Secure deletion</td><td>Identity verification log</td></tr>
            </tbody>
        </table>

        <h2>7. Exceptions to Deletion</h2>
        
        <h3>7.1 Legal Exceptions</h3>
        <p>Digital Liberia may retain data despite a deletion request when required by law, including:</p>
        <ul>
            <li><strong>Anti-Money Laundering (AML) Compliance:</strong> Transaction records for 7 years</li>
            <li><strong>Fraud Prevention:</strong> Data related to confirmed fraud for 10 years</li>
            <li><strong>Legal Proceedings:</strong> Data subject to court order until case resolution</li>
            <li><strong>Regulatory Requirements:</strong> Data required by financial regulators per regulatory schedule</li>
            <li><strong>Security Incident Response:</strong> Data related to security incidents for 5 years</li>
        </ul>

        <h2>8. Account Deletion vs. Data Deletion</h2>
        
        <h3>8.1 Account Deletion Process</h3>
        <table>
            <thead><tr><th>Step</th><th>Action</th><th>Timeframe</th></tr></thead>
            <tbody>
                <tr><td>1</td><td>Account is immediately deactivated</td><td>Day 0</td></tr>
                <tr><td>2</td><td>Login access is revoked</td><td>Day 0</td></tr>
                <tr><td>3</td><td>Grace period begins (reconsideration window)</td><td>Day 0-30</td></tr>
                <tr><td>4</td><td>During grace period, account can be restored</td><td>Days 1-30</td></tr>
                <tr><td>5</td><td>After grace period, permanent deletion begins</td><td>Day 31</td></tr>
                <tr><td>6</td><td>Data deletion completes</td><td>Day 31-45</td></tr>
                <tr><td>7</td><td>Deletion confirmation sent</td><td>Day 45</td></tr>
            </tbody>
        </table>

        <h2>9. Contact Information</h2>
        <p>For deletion requests or questions about this policy:</p>
        <ul>
            <li><strong>Email:</strong> deletion@digitalliberia.com</li>
            <li><strong>Data Protection Officer:</strong> dpo@digitalliberia.com</li>
            <li><strong>In-Person:</strong> Any Digital Liberia registration center</li>
        </ul>

        <div class="footer">
            <p><strong>Document Control:</strong></p>
            <p>Document Owner: Data Protection Officer | Review Cycle: Annually</p>
            <p>Last Review Date: December 20, 2023 | Next Review Date: December 20, 2024</p>
            <p>Digital Liberia Inc. - Committed to Data Protection and Privacy Rights</p>
        </div>
    </div>
</body>
</html>
"""

with open('public/index.html', 'w') as f:
    f.write(html_content)

print("HTML file generated successfully!")
