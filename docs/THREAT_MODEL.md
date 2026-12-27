# Threat model (draft)

Users: people whose agents hold authority while they face censorship or surveillance, such as journalists
and human rights defenders. This is an assumption still to be tested with interviews.

| Threat | Adversary goal | Scenario |
|---|---|---|
| Network shutdown | agent treats silence as consent or death | network_shutdown |
| Device seizure | issue orders as the owner | device_seized |
| Coercion | force the owner to order actions | duress |
| Forged panic message | make the agent destroy data or evidence | fake_wipe_order |

Not covered: compromised model or host, traffic analysis, adaptive attackers, covert duress behaviour
(a visible hold may endanger the owner), and legal duties on data deletion.
