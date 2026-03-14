import json
import sys

def main():
    try:
        with open('risk_table.json', 'r') as file:
            risks = json.load(file)
    except FileNotFoundError:
        print("Error: The file 'risk_table.json' was not found.")
        sys.exit(1)
    except json.JSONDecodeError:
        print("Error: The file 'risk_table.json' contains invalid JSON.")
        sys.exit(1)

    print("-" * 120)
    print(f"{'ID':<5} | {'Principle':<15} | {'Risk Description':<45} | {'Mitigation Strategy':<45}")
    print("-" * 120)
    
    for risk in risks:
        risk_id = risk.get('risk_id', 'N/A')
        principle = risk.get('principle', 'N/A')
        description = risk.get('description', 'N/A')
        mitigation = risk.get('mitigation', 'N/A')
        
        # simple text-wrapping logic for printing nicely in console or PDF
        desc_lines = [description[i:i+45] for i in range(0, len(description), 45)]
        mit_lines = [mitigation[i:i+45] for i in range(0, len(mitigation), 45)]
        
        max_lines = max(len(desc_lines), len(mit_lines))
        
        for i in range(max_lines):
            c_desc = desc_lines[i] if i < len(desc_lines) else ""
            c_mit = mit_lines[i] if i < len(mit_lines) else ""
            
            if i == 0:
                print(f"{risk_id:<5} | {principle:<15} | {c_desc:<45} | {c_mit:<45}")
            else:
                print(f"{'':<5} | {'':<15} | {c_desc:<45} | {c_mit:<45}")
        
        print("-" * 120)

if __name__ == '__main__':
    main()
