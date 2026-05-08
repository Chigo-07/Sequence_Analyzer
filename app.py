from flask import Flask, render_template, request
from sequence_utils import (
    validate_sequence,
    detect_type,
    nucleotide_count,
    translate_seq,
    transcribe_seq,
    reverse_transcribe,
    to_protein
)

import os

app = Flask(__name__)

MAX_FILE_SIZE = 1 * 1024 * 1024  # 1MB


@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    error = None
    sequence = ""
    selected_ops = request.form.getlist("operations")

    if request.method == "POST":

        uploaded_file = request.files.get("sequence_file")
        textarea_sequence = request.form.get("sequence", "").strip()

        try:
            # FILE INPUT
            if uploaded_file and uploaded_file.filename != "":
                uploaded_file.seek(0, os.SEEK_END)
                file_size = uploaded_file.tell()
                uploaded_file.seek(0)

                if file_size > MAX_FILE_SIZE:
                    raise ValueError("File exceeds 1 MB limit.")

                try:
                    sequence = uploaded_file.read().decode("utf-8")
                except UnicodeDecodeError:
                    raise ValueError("Only UTF-8 encoded text files are allowed.")

            # TEXTAREA INPUT
            elif textarea_sequence:
                sequence = textarea_sequence

            else:
                raise ValueError("Please provide a sequence or upload a file.")

            # VALIDATE
            cleaned_sequence = validate_sequence(sequence)

            seq_type = detect_type(cleaned_sequence)

            for op in selected_ops:

                # 1. Identify Type
                if op == "type":
                    results.append({
                        "kind": "type",
                        "label": seq_type
                    })

                # 2. Composition
                elif op == "composition":
                    counts, percentages = nucleotide_count(cleaned_sequence)

                    results.append({
                        "kind": "composition",
                        "counts": counts,
                        "percentages": percentages
                    })

                # 3. DNA -> RNA
                elif op == "translate":
                    translated = translate_seq(cleaned_sequence)

                    results.append({
                        "kind": "sequence",
                        "title": "DNA → mRNA",
                        "sequence": translated
                    })

                # 4. Complementary DNA
                elif op == "transcribe":
                    transcribed = transcribe_seq(cleaned_sequence)

                    results.append({
                        "kind": "sequence",
                        "title": "Complementary Strand",
                        "sequence": transcribed
                    })

                # 5. RNA -> DNA
                elif op == "reverse":
                    reversed_seq = reverse_transcribe(cleaned_sequence)

                    results.append({
                        "kind": "sequence",
                        "title": "RNA → DNA",
                        "sequence": reversed_seq
                    })

                # 6. Protein
                elif op == "protein":
                    protein, warning = to_protein(cleaned_sequence)

                    results.append({
                        "kind": "protein",
                        "protein": protein,
                        "warning": warning
                    })

        except ValueError as e:
            error = str(e)

    return render_template(
        "index.html",
        results=results,
        error=error,
        sequence=sequence,
        selected_ops=selected_ops
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)