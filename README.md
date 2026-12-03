# BLAST-Based DNA Sequence Similarity Analysis of the Human INS Gene

## Project Overview
This project focuses on analysing the human insulin (INS) gene sequence using NCBI BLAST and Python. The objective is to identify similar DNA sequences in public nucleotide databases and interpret their sequence similarity.

## Objectives
- Retrieve a human insulin gene DNA sequence from NCBI.
- Perform nucleotide sequence similarity searching using BLASTN.
- Interpret sequence alignment results.
- Explore the taxonomy of matching sequences.
- Extract BLAST results using Python and Biopython.
- Visualise sequence identity, E-values and alignment scores.

## Dataset Information
- Organism: *Homo sapiens*
- Gene: INS (Insulin)
- Accession: NG_007114.1
- Sequence length: 8,416 bp

## Tools and Technologies
- NCBI Nucleotide Database
- NCBI BLASTN
- Python
- Biopython
- Pandas
- Matplotlib
- NumPy
- Visual Studio Code

## Methodology
1. Retrieved the human INS gene reference sequence from NCBI in FASTA format.
2. Submitted the sequence to NCBI BLASTN.
3. Examined sequence alignments, percentage identity, E-values and alignment scores.
4. Explored the taxonomy of matching database records.
5. Downloaded BLAST results in XML format.
6. Used Biopython to extract alignment information.
7. Used Pandas to organise the results into a CSV file.
8. Generated graphs using Matplotlib.


## Results and Visualisation
The Python analysis extracted 292 alignment records from the BLAST XML results.

Three visualisations were generated:
- Percentage identity distribution.
- E-value distribution.
- Top 10 subject accessions by highest Bit Score.

The BLAST results showed high sequence similarity among several database alignments. The alignment results were further examined using percentage identity, E-values and Bit Scores.

Note: The number of alignment records does not represent the number of unique genes or organisms.

![BLAST Analysis Graphs](BLAST_Improved_Analysis_Graphs.png)

## Conclusion
This project demonstrates the application of sequence similarity searching and Python-based analysis in bioinformatics. It provided practical experience in DNA sequence retrieval, BLAST interpretation, taxonomy exploration, data extraction and scientific visualisation.


## References
- NCBI Nucleotide Database: https://www.ncbi.nlm.nih.gov/nuccore/NG_007114.1
- NCBI BLAST: https://blast.ncbi.nlm.nih.gov/Blast.cgi
- Biopython Documentation: https://biopython.org/

## Author
NANDA KUMAR G 
