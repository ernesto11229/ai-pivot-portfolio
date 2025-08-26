import pandas as pd
from pathlib import Path
from common.llm import chat

INPUT = Path("data/ceramics/products.csv")
OUT = Path("outputs/ceramics")
OUT.mkdir(parents=True, exist_ok=True)

PROMPT = """You are an e-commerce copywriter.
Write two SEO product descriptions (English and Spanish), each 90–120 words.
Include: Title (SEO), short tagline (<80 chars), 3–5 bullet features, and description with care tips + cultural note.
Return clearly separated EN and ES sections.

Details:
{details}
"""

def to_details(r) -> str:
    return (f"SKU: {r.sku}\nTitle: {r.title}\nMaterial: {r.material}\nStyle: {r.style}\n"
            f"Color: {r.color}\nDimensions (cm): {r.dimensions_cm}\nHandmade: {r.handmade}\n"
            f"Origin: {r.origin}\nNotes: {r.notes}")

def main():
    df = pd.read_csv(INPUT)
    for row in df.itertuples(index=False):
        content = chat(PROMPT.format(details=to_details(row)),
                       system="You write high-converting ecommerce copy.", temperature=0.4)
        (OUT / f"{row.sku}_copy.txt").write_text(content, encoding="utf-8")
        print(f"Created outputs/ceramics/{row.sku}_copy.txt")

if __name__ == "__main__":
    main()
