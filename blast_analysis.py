
from Bio.Blast import NCBIXML
import pandas as pd

# Step 1: Read BLAST XML file
xml_file = "blast_results.xml"

with open(xml_file, "r") as file:
    blast_record = NCBIXML.read(file)

# Step 2: Extract alignment information
results = []

for alignment in blast_record.alignments:
    for hsp in alignment.hsps:

        identity = (hsp.identities / hsp.align_length) * 100

        results.append({
            "Organism / Description": alignment.hit_def,
            "Accession": alignment.accession,
            "Identity (%)": round(identity, 2),
            "E-value": hsp.expect,
            "Bit Score": hsp.bits,
            "Alignment Length": hsp.align_length,
            "Query Start": hsp.query_start,
            "Query End": hsp.query_end,
            "Subject Start": hsp.sbjct_start,
            "Subject End": hsp.sbjct_end,
            "Gaps": hsp.gaps
        })

# Step 3: Create a DataFrame
df = pd.DataFrame(results)

# Step 4: Save results
df.to_csv("BLAST_Analysis_Results.csv", index=False)

print("BLAST analysis completed!")
print("Total alignments:", len(df))
print("Results saved successfully!")
