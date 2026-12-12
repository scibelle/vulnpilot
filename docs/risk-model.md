# Risk Model v0.1

Project hypothesis (not an industry standard):
Risk = 0.20*CVSS_normalized + 0.20*EPSS_normalized
     + 0.25*KEV + 0.15*Exposure + 0.20*Business_Criticality

All components are normalized to 0-100. Missing intelligence is treated as zero
in v0.1 and must be displayed as missing, not as proof of no risk.
Thresholds: Critical >=80, High >=60, Medium >=35, Low <35.
