import os
import pikepdf

print("Real PDF compression started...")

input_folder = r"C:\path\to\your\pdfs"
output_folder = os.path.join(input_folder, "compressed")

# Make sure the output folder exists
os.makedirs(output_folder, exist_ok=True)

for file in os.listdir(input_folder):
    if file.lower().endswith(".pdf"):
        input_path = os.path.join(input_folder, file)
        output_path = os.path.join(output_folder, file)
        print(f"Compressing: {file}")

        try:
            with pikepdf.open(input_path) as pdf:
                pdf.save(
                    output_path,
                    compress_streams=True,
                    recompress_flate=True,
                    object_stream_mode=pikepdf.ObjectStreamMode.generate,
                    preserve_pdfa=False
                )
            print(f"✅ Compressed and saved: {output_path}")
        except Exception as e:
            print(f"❌ Error compressing {file}: {e}")

print("\nAll possible PDFs have been processed!")
print("Real PDF compression completed.")