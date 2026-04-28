input_file = 'procedure_semantic_features.csv'
output_file = 'procedure_semantic_features_fixed.csv'

with open(input_file, 'r', encoding='utf-8') as f_in, \
     open(output_file, 'w', encoding='utf-8') as f_out:
    
    for line in f_in:
        # 去掉行尾的换行符
        line = line.strip()
        
        # 找到逗号的所有位置
        comma_indices = [i for i, char in enumerate(line) if char == ',']
        
        # 逻辑：如果这一行有 6 个或更多的逗号，只截取到第 6 个逗号之前
        # 索引 0, 1, 2, 3, 4 是前 5 个字段之间的分隔符，第 5 个索引（第 6 个逗号）是末尾多出来的
        if len(comma_indices) >= 6:
            # 找到第 6 个逗号的位置（索引为 5）
            sixth_comma_pos = comma_indices[5]
            fixed_line = line[:sixth_comma_pos]
        else:
            fixed_line = line
            
        f_out.write(fixed_line + '\n')

print(f"Done! Cleaned file saved as {output_file}")