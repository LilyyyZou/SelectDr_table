import pandas as pd

# 当前的文件名
input_file = 'rvu_features_cleaned.csv'
# 最终产出的文件名
output_file = 'rvu_features.csv'

# 1. 直接读取（不要 skiprows，因为预览显示第一行已经是表头了）
df = pd.read_csv(input_file)

# 2. 定义你现在想要保留的列（根据你预览中显示的列名）
keep_columns = [
    'CPT_Code', 
    'Work_RVU', 
    'Non_Facility_PE_RVU', 
    'Facility_PE_RVU', 
    'MP_RVU', 
    'Global_Days'
]

# 3. 检查这些列是否存在并筛选
available_cols = [col for col in keep_columns if col in df.columns]

if not available_cols:
    print("错误：在当前文件中未找到目标列！请检查列名拼写是否与预览一致。")
else:
    # 筛选列
    df_final = df[available_cols].copy()
    
    # 4. 保存为新文件
    df_final.to_csv(output_file, index=False)
    
    print(f"✅ 处理完成！")
    print(f"已从 {input_file} 提取数据。")
    print(f"新文件 '{output_file}' 已去掉 Modifier 和 Description。")
    print(f"当前保留列：{df_final.columns.tolist()}")