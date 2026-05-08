CODON_TABLE = {
    "UUU": "Phe", "UUC": "Phe",
    "UUA": "Leu", "UUG": "Leu",
    "AUG": "Met",

    "UCU": "Ser", "UCC": "Ser",
    "UCA": "Ser", "UCG": "Ser",

    "UAU": "Tyr", "UAC": "Tyr",

    "UGU": "Cys", "UGC": "Cys",

    "UGG": "Trp",

    "UAA": "STOP",
    "UAG": "STOP",
    "UGA": "STOP"
}


def validate_sequence(sequence):
    cleaned = "".join(sequence.split()).upper()

    allowed = set("ATGCU")

    if not cleaned:
        raise ValueError("Sequence is empty.")

    if any(ch not in allowed for ch in cleaned):
        raise ValueError("Invalid characters detected.")

    if "T" in cleaned and "U" in cleaned:
        raise ValueError("Sequence cannot contain both T and U.")

    return cleaned


def detect_type(sequence):
    if "U" in sequence:
        return "RNA"
    return "DNA"


def nucleotide_count(sequence):
    counts = {}
    percentages = {}

    total = len(sequence)

    for nucleotide in sorted(set(sequence)):
        count = sequence.count(nucleotide)
        counts[nucleotide] = count
        percentages[nucleotide] = round((count / total) * 100, 2)

    return counts, percentages


def translate_seq(sequence):
    if detect_type(sequence) == "RNA":
        return sequence
    return sequence.replace("T", "U")


def transcribe_seq(sequence):
    dna_complement = {
        "A": "T",
        "T": "A",
        "G": "C",
        "C": "G",
        "U": "A"
    }

    return "".join(dna_complement.get(base, base) for base in sequence)


def reverse_transcribe(sequence):
    return sequence.replace("U", "T")


def to_protein(sequence):

    rna_sequence = translate_seq(sequence)

    protein = []
    warning = None

    if len(rna_sequence) % 3 != 0:
        warning = "Sequence length is not divisible by 3. Incomplete codon ignored."

    for i in range(0, len(rna_sequence) - 2, 3):
        codon = rna_sequence[i:i+3]
        amino = CODON_TABLE.get(codon, "Unknown")

        protein.append({
            "codon": codon,
            "amino": amino
        })

    return protein, warning