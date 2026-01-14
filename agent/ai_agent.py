from transformers import pipeline

generator = pipeline("text-generation", model="EleutherAI/gpt-neo-125M")

def analyze_ot_risk(cve_id, description):
    prompt = f"Instruction: You are an OT/ICS Security Expert. Explain why this CVE is dangerous for a factory in 2 short bullet points.\n\nCVE: {cve_id}\nDescription: {description}\n\nExpert Analysis:"
    
    result = generator(
        prompt,
        max_new_tokens=100,
        do_sample=True,
        temperature=0.5, 
        truncation=True
    )
    
    analysis = result[0]['generated_text']
    # Remove duplicate lines
    lines = analysis.split("\n")
    lines_unique = []
    for line in lines:
        if line.strip() and line not in lines_unique:
            lines_unique.append(line)
    return "\n".join(lines_unique)

if __name__ == "__main__":
    test_desc = "This vulnerability affects Siemens PLCs used in industrial control systems."
    print("===== OT Risk Analysis =====")
    print(analyze_ot_risk("CVE-TEST-1234", test_desc))
