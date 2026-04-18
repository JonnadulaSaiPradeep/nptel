import json

with open('script.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

with open('dump.json', 'r', encoding='utf-8') as f:
    dump_data = json.load(f)

dump_str = json.dumps(dump_data, separators=(',', ':'))
dump_inner = dump_str[1:-1] # strip outer {}

# We need to replace the last closing "}" of quizzesData.
# In script.js it is:
#     }
# };
# Find the index of "};\n" or "};" right after the last quiz.
target = '    }\n};\n'
if target in js_content:
    new_js_content = js_content.replace(target, '    },\n' + dump_inner + '\n};\n')
    with open('script.js', 'w', encoding='utf-8') as f:
        f.write(new_js_content)
    print("Successfully updated script.js with new questions")
else:
    print("Target string not found in script.js")
