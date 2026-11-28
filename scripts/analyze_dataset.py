import pandas as pd

df = pd.read_excel("data/devsecops_pipeline_security_dataset.xlsx")

print("=== SECURESTACK DEVSECOPS SECURITY INSIGHTS ===")
print(f"Total Pipeline Records Analyzed: {len(df)}\n")

print("1. Vulnerability Severity Breakdown:")
print(df["Vulnerability_Severity"].value_counts().to_string())

print("\n2. Top Vulnerable Dependencies:")
print(df["Dependency_List"].value_counts().head(5).to_string())

print("\n3. Publicly Exposed Infrastructure Resources:")
exposed = df[df["Public_Exposure"] == "Yes"]
print(f"Total Publicly Exposed: {len(exposed)} / {len(df)}")
print(exposed["Infrastructure_Script"].value_counts().to_string())

print("\n4. Critical/High Risks in Deploy Stage:")
risky_deploy = df[
    (df["CI_CD_Pipeline_Stage"] == "Deploy") &
    (df["Vulnerability_Severity"].isin(["Critical", "High"]))
]
print(f"Critical/High issues reaching Deploy stage: {len(risky_deploy)}")
print(risky_deploy[["Repository_Name", "Dependency_List", "Vulnerability_Severity", "Resource_Type"]].head(10).to_string(index=False))
