def read_fasta(filename):
    sequences = {}
    header = None
    seq_lines = []
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if line.startswith(">"):
                if header:
                    sequences[header] = "".join(seq_lines)
                header = line[1:]  # remove ">"
                seq_lines = []
            else:
                seq_lines.append(line)
        # save last sequence
        if header:
            sequences[header] = "".join(seq_lines)
    return sequences
if __name__ == "__main__":
    fasta_file = input("Enter FASTA file name: ")
    data = read_fasta(fasta_file)
    for header, seq in data.items():
        print(f"\n>{header}")
        print(f"Length: {len(seq)}")
        print(seq[:60] + "..." if len(seq) > 60 else seq)
