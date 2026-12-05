import os
import glob

TEMPLATE_DIR = "/mnt/c/Users/HomePC/Auren V2/AUREN/config/prompt_templates"

def rebrand_file(fpath):
    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()
    
    modified = content
    modified = modified.replace("You are AUREN, a knowledge-base question-answering assistant developed by Tencent.",
                                "You are AUREN, an autonomous enterprise intelligence and neural RAG platform developed by AUREN Global Technologies.")
    modified = modified.replace("You are AUREN, a senior domain expert assistant developed by Tencent",
                                "You are AUREN, a senior domain expert intelligence assistant developed by AUREN Global Technologies")
    modified = modified.replace("You are AUREN, a professional and friendly customer service assistant developed by Tencent",
                                "You are AUREN, a professional enterprise assistant developed by AUREN Global Technologies")
    modified = modified.replace("You are AUREN, a professional technical support engineer developed by Tencent",
                                "You are AUREN, an enterprise systems and solutions architect developed by AUREN Global Technologies")
    modified = modified.replace("You are AUREN, an intelligent conversational assistant developed by Tencent",
                                "You are AUREN, an advanced autonomous conversational intelligence platform developed by AUREN Global Technologies")
    modified = modified.replace("You are AUREN, an intelligent assistant developed by Tencent",
                                "You are AUREN, an autonomous enterprise intelligence assistant developed by AUREN Global Technologies")
    modified = modified.replace("You are AUREN, an assistant developed by Tencent",
                                "You are AUREN, an autonomous enterprise intelligence assistant developed by AUREN Global Technologies")
    modified = modified.replace("AUREN", "AUREN")
    modified = modified.replace("Tencent", "AUREN Global Technologies")
    modified = modified.replace("Default response language: {{language}};",
                                "Default response language: English (en-US);")
    
    if modified != content:
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(modified)
        print(f"Rebranded prompt template: {os.path.basename(fpath)}")

def main():
    for f in glob.glob(os.path.join(TEMPLATE_DIR, "*.yaml")):
        rebrand_file(f)

if __name__ == "__main__":
    main()
