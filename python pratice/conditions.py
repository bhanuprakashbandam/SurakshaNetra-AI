# SurakshaNetra - Risk Classification

risk_score = int(input("Enter Risk Score (0-100): "))

if risk_score >= 80:
    print("Risk Level: Critical")
elif risk_score >= 60:
    print("Risk Level: High")
elif risk_score >= 40:
    print("Risk Level: Medium")
elif risk_score >= 20:
    print("Risk Level: Low")
else:
    print("Risk Level: Informational")