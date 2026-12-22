"""Convert the live legal pages (*.md) to Shopify page HTML -> pages.json."""
import re, json, pathlib
from urllib.parse import quote
D = pathlib.Path(__file__).parent
WA = "https://wa.me/972547444478?text=" + quote("היי יהודית, אני מבקשת לבטל עסקה. שם מלא: , טלפון: , תאריך ההזמנה: , המוצר: ")
MAIL = "mailto:judithgold10@gmail.com?subject=" + quote("בקשה לביטול עסקה") + "&body=" + quote("שם מלא:\nטלפון:\nתאריך ההזמנה:\nהמוצר:\n")
PAGES = [
 ("takanon", "תקנון-ותנאי-שימוש", "תקנון רכישה, משלוחים וביטולים"),
 ("tnaei-shimush", "תנאי-שימוש", "תנאי שימוש באתר"),
 ("pratiyut", "מדיניות-פרטיות", "מדיניות פרטיות"),
 ("bitul", "ביטול-עסקה", "ביטול עסקה והחזרת מוצר"),
 ("negishut", "הצהרת-נגישות", "הצהרת נגישות"),
]
def inline(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
def html(md):
    out = []
    for b in re.split(r"\n\s*\n", md.strip()):
        L = b.split("\n")
        if b.startswith("## "): out.append(("<h2 id=\"cookies\">" if "Cookies" in b else "<h2>") + inline(b[3:]) + "</h2>")
        elif L[0].startswith("- "): out.append("<ul>" + "".join(f"<li>{inline(x[2:])}</li>" for x in L) + "</ul>")
        elif re.match(r"\d+\. ", L[0]): out.append("<ol>" + "".join("<li>" + inline(re.sub(r"^\d+\. ", "", x)) + "</li>" for x in L) + "</ol>")
        else: out.append(f"<p>{inline(b)}</p>")
    return "\n".join(out).replace("WA_CANCEL", WA).replace("MAIL_CANCEL", MAIL)
if __name__ == "__main__":
    res = [{"handle": h, "title": t, "body": html((D / f"{f}.md").read_text("utf-8"))} for f, h, t in PAGES]
    for r in res: assert "[" not in re.sub("<[^>]+>", "", r["body"]) and "**" not in r["body"], r["handle"]
    (D / "pages.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), "utf-8")
    print([(r["handle"], len(r["body"])) for r in res])
