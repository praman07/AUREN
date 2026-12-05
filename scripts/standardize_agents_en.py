import yaml

with open('/mnt/c/Users/HomePC/Auren V2/AUREN/config/builtin_agents.yaml', 'r', encoding='utf-8') as f:
    data = yaml.safe_load(f)

for agent in data.get('builtin_agents', []):
    i18n = agent.get('i18n', {})
    default_info = i18n.get('default', {})
    name = default_info.get('name', '')
    desc = default_info.get('description', '')
    
    # Overwrite all locales with the English text
    for lang in list(i18n.keys()):
        i18n[lang]['name'] = name
        i18n[lang]['description'] = desc

with open('/mnt/c/Users/HomePC/Auren V2/AUREN/config/builtin_agents.yaml', 'w', encoding='utf-8') as f:
    yaml.dump(data, f, allow_unicode=True, sort_keys=False)

print("BUILTIN AGENTS LOCALIZATION STANDARDIZED TO ENGLISH")
