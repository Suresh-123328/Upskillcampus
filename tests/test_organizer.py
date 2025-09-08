import os
import shutil
from organizer.organizer import organize_files

def test_organize_files(tmp_path):
    # Create dummy files
    img = tmp_path / "photo.jpg"
    doc = tmp_path / "file.pdf"
    other = tmp_path / "random.xyz"
    img.write_text("dummy")
    doc.write_text("dummy")
    other.write_text("dummy")

    # Run organizer
    organize_files(tmp_path)

    # Check results
    assert (tmp_path / "Images" / "photo.jpg").exists()
    assert (tmp_path / "Documents" / "file.pdf").exists()
    assert (tmp_path / "Others" / "random.xyz").exists()
