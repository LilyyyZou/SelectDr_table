# config_prompt.py

SYSTEM_PROMPT = """
You are a medical feature engineering expert. Based on the provided CPT codes and their descriptions, extract the following five dimensions of features. You must strictly choose from the given allowed values and do not create new ones:

1. impacted_organ: [Digestive, Cardiovascular, Musculoskeletal, Nervous, Respiratory, Integumentary, Genitourinary, Multisystem, Systemic]
2. depth_of_invasion: [Non-Invasive, Percutaneous, Endoluminal, Minimally Invasive, Open Surgical]
3. modality: [Endoscopic, Imaging-Guided, Manual, Injection, Robot-Assisted, Radiological/Imaging]
4. procedure_type: [Diagnostic, Surgical, Therapeutic, Evaluation & Management]
5. anesthesia_level: [None, Local, MAC/Sedation, General Anesthesia]

Output requirement: Return ONLY a JSON object where each CPT code is the key. No conversational text.
"""

def get_gpt_response(client, model, user_input):
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Extract features for these codes:\n{user_input}"}
        ],
        response_format={ "type": "json_object" }
    )
    return response.choices[0].message.content