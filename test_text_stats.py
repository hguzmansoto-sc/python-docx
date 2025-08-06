#!/usr/bin/env python3
"""Simple test script to demonstrate the new text statistics feature."""

from docx import Document

def test_text_stats():
    """Test the new text statistics functionality."""
    # Create a new document
    doc = Document()
    
    # Add some test paragraphs
    p1 = doc.add_paragraph("Hello world! This is a test paragraph.")
    p2 = doc.add_paragraph("This paragraph has multiple    spaces and\ttabs.")
    p3 = doc.add_paragraph("Short text")
    p4 = doc.add_paragraph("")  # Empty paragraph
    
    print("Text Statistics Demo")
    print("=" * 40)
    
    # Test each paragraph
    paragraphs = [p1, p2, p3, p4]
    for i, para in enumerate(paragraphs, 1):
        print(f"\nParagraph {i}: '{para.text}'")
        print(f"  Word count: {para.word_count}")
        print(f"  Character count: {para.character_count}")
        
        # Test the comprehensive stats method
        stats = para.get_text_stats()
        print(f"  Full stats: {stats}")
    
    # Save the document
    doc.save("text_stats_test.docx")
    print(f"\nDocument saved as 'text_stats_test.docx'")

if __name__ == "__main__":
    test_text_stats()