from pathlib import Path
import re,sys
ROOT=Path(__file__).resolve().parent
def body(p):
    s=re.split(r"(?m)^##\s*(?:资料与注释|参考资料)\s*$",p.read_text(encoding="utf-8-sig"))[0]
    s=re.sub(r"(?ms)^```.*?^```[^\n]*","",s)
    s=re.sub(r"(?m)^#{1,6}\s+.*$|^\[\^.*?\]:.*$","",s)
    s=re.sub(r"!\[.*?\]\(.*?\)|`[^`]*`","",s)
    return re.sub(r"\[(.*?)\]\([^)]*\)",r"\1",s).strip()
def count(s):
    return len(re.findall(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\U00020000-\U0002ffff\U00030000-\U000323af]",s))
if __name__=="__main__":
    total=0
    paths=sorted((ROOT/"chapters").glob("[0-9][0-9][0-9]-*.md"))
    for p in paths:
        n=count(body(p))
        total+=n
        print(f"{n:6d}  {p.stem}")
    print(f"共 {len(paths)} 章，正文净汉字 {total}，平均 {total/max(1,len(paths)):.0f}")
