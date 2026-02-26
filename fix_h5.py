import json

path = r"c:\Users\Arsh\Desktop\Domain Gan Implementation\notebooks\Model.ipynb"
with open(path, 'r', encoding='utf-8') as f:
    data = json.load(f)

for cell in data['cells']:
    if cell['cell_type'] == 'code':
        source = cell['source']
        for i, line in enumerate(source):
            # Find and replace all string literals for H5 weights to the Keras 3 standard .weights.h5
            if '".h5"' in line:
                source[i] = line.replace('".h5"', '".weights.h5"')
            if "'.h5'" in line:
                source[i] = line.replace("'.h5'", "'.weights.h5'")

with open(path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=1)
print("Notebook H5 extensions updated to Keras 3 format.")
