"""Offline reference-based evaluation. No LLM keys or network requests required."""
import argparse
from collections import Counter
import json
import re
import statistics

def tokens(text):
    return re.findall(r"\w+",text.casefold(),flags=re.UNICODE)

def score(reference,prediction,required=()):
    ref,pred=tokens(reference),tokens(prediction)
    overlap=sum((Counter(ref)&Counter(pred)).values())
    precision=overlap/len(pred) if pred else 0.0
    recall=overlap/len(ref) if ref else 0.0
    f1=2*precision*recall/(precision+recall) if precision+recall else 0.0
    if not ref and not pred: f1=1.0
    normalized=" ".join(pred)
    missing=[phrase for phrase in required if " "+ " ".join(tokens(phrase))+" " not in " "+normalized+" "]
    return {"exact_match":ref==pred,"token_f1":f1,"required_pass":not missing,"missing":missing}

def evaluate(records):
    rows=[]
    for item in records:
        rows.append({"id":item["id"],**score(item["reference"],item["prediction"],item.get("required",[]))})
    return {"count":len(rows),"mean_token_f1":statistics.mean(x["token_f1"] for x in rows) if rows else None,"exact_match_rate":statistics.mean(x["exact_match"] for x in rows) if rows else None,"required_pass_rate":statistics.mean(x["required_pass"] for x in rows) if rows else None,"results":rows}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset");args=parser.parse_args()
    with open(args.dataset,encoding="utf-8") as f:
        print(json.dumps(evaluate(json.loads(line) for line in f if line.strip()),indent=2))
if __name__=="__main__": main()
