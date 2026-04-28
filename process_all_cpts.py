import pandas as pd
import json
import os
import time
from openai import OpenAI
from config_prompt import get_gpt_response

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def main():
    input_file = 'rvu_features_cleaned.csv'
    if not os.path.exists(input_file):
        print(f"Error: Could not find {input_file} in current directory.")
        return

    df_rvu = pd.read_csv(input_file)
    unique_df = df_rvu[['CPT_Code', 'Description']].drop_duplicates().dropna()
    all_tasks = unique_df.to_dict('records')
    total_codes = len(all_tasks)
    print(f"Loaded {total_codes} unique CPT codes from {input_file}.")
    
    all_results = {}
    batch_size = 25

    print("Starting extraction with OpenAI GPT-4o-mini...")
    
    for i in range(0, len(all_tasks), batch_size):
        batch = all_tasks[i : i + batch_size]
        current_batch_num = i // batch_size + 1
        print(f"Processing Batch {current_batch_num} (Codes {i} to {min(i+batch_size, total_codes)})...")
        
        user_input = "\n".join([f"{item['CPT_Code']}: {item['Description']}" for item in batch])
        
        try:
            raw_json_str = get_gpt_response(client, "gpt-4o-mini", user_input)
            batch_dict = json.loads(raw_json_str)
            
            all_results.update(batch_dict)
            
        except Exception as e:
            print(f"Error in Batch {current_batch_num}: {e}")
            continue

    if all_results:
        final_df = pd.DataFrame.from_dict(all_results, orient='index')
        final_df.index.name = 'CPT_Code'
        final_df.reset_index(inplace=True)

        output_file = 'procedure_semantic_features.csv'
        final_df.to_csv(output_file, index=False)
        
        print("\n" + "="*30)
        print(f"EXTRACTION COMPLETE!")
        print(f"Processed: {len(final_df)} codes")
        print(f"Result saved to: {output_file}")
        print("="*30)
    else:
        print("No results were generated.")

if __name__ == "__main__":
    main()