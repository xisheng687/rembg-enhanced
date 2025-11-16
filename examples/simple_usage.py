#!/usr/bin/env python3
"""
Simple usage example for rembg-enhanced

This shows the most basic way to use the library.
"""

import sys
sys.path.insert(0, '..')  # Add parent directory to path

from rembg_enhanced import remove_background

# Example 1: Basic usage
print("Example 1: Basic background removal")
result = remove_background('input.jpg', 'output.png')

if result['success']:
    print(f"✅ Success! Saved to: {result['output_path']}")
    print(f"⏱️  Processing time: {result['processing_time']}s")
else:
    print(f"❌ Failed: {result['error']}")

# Example 2: With custom parameters
print("\nExample 2: With alpha matting for better edges")
result = remove_background(
    'product.jpg',
    'product_nobg.png',
    model='u2net',           # Try 'u2netp' for faster processing
    alpha_matting=True,      # Better edges, but slower
    post_process_mask=True   # Smoother edges
)

print(f"Result: {result}")
