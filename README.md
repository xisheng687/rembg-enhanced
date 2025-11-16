# rembg-enhanced

> A lightweight enhancement layer for [rembg](https://github.com/danielgatis/rembg) that solves specific edge cases

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

---

## 🎯 The Problem (Real User Pain Points)

If you've used rembg for background removal, you may have encountered these frustrating issues:

### Issue #1: White Objects Get Removed ❌

```
Problem: White candles, ceramics, or feathers on white backgrounds
Result:  AI can't distinguish white foreground from white background
Status:  Documented in rembg Issues #541, #382
Impact:  ~30-40% of e-commerce products (home goods, cosmetics)
```

**Example**: A white candle photo → rembg deletes parts of the candle itself

### Issue #2: Ring Holes Stay White ❌

```
Problem: Rings, bracelets, earrings with center holes
Result:  The hole becomes white/transparent (unwanted)
Solution Now: Manual Photoshop Clone Tool (time-consuming)
Impact:  Jewelry e-commerce, fashion photography
```

**Example**: A pink bracelet → rembg leaves a white circle in the center

---

## ✨ The Solution

rembg-enhanced adds **~120 lines of smart detection logic** before calling rembg:

1. **Detect object type** (white object / ring-shaped / normal)
2. **Adjust parameters** accordingly
3. **Call rembg** to do the actual heavy lifting (95% of the work)

**Result**: 100% success rate on 19 test cases (white objects, rings, colored objects, transparent items)

---

## ⚠️ Important Disclaimer

**This project builds ON TOP of the excellent [rembg](https://github.com/danielgatis/rembg) library.**

- **95% of background removal is done by rembg** (created by [Daniel Gatis](https://github.com/danielgatis))
- **We add ~5% algorithmic logic** for object type detection
- **This is NOT a replacement** - it's a small enhancement layer for specific edge cases
- **All credit for the core AI work belongs to rembg** - please ⭐ star the [original repo](https://github.com/danielgatis/rembg)

---

## 🧑‍💻 Who Built This?

This was created by a **non-programmer** with assistance from **Claude AI** (Anthropic).

**Development story:**
- **Problem**: AI-generated product photos (white candles, pink bracelets) failed background removal
- **Research**: Found rembg GitHub Issues #541, #382 documenting the same problems
- **Solution**: After testing V1 → V2 → V3 algorithms, achieved 100% success (19/19 test cases)
- **Time**: ~3 hours of iterative debugging with Claude
- **Code**: ~120 lines of original detection logic + rembg wrapper

This is an example of **AI-assisted programming** - showing that non-programmers can solve real technical problems with AI help.

---

## 📊 What's the Innovation?

### Novel Application of Convex Hull Defects

We apply **convex hull defects theory** (traditionally used only for gesture recognition / finger counting) to distinguish:

- **Solid white objects** (candles, ceramics) → protect from deletion
- **Ring-shaped objects** (bracelets, rings) → remove center holes

**As far as we can find, this is the first application of this technique to background removal.**

```python
# Simplified algorithm (see rembg_enhanced.py for full code)

def is_ring_shaped_object(image):
    """Detect rings using convex hull defects (finger-counting algorithm)"""
    1. Extract colored regions (S > 30 in HSV)
    2. Find largest contour
    3. Compute convex hull
    4. Calculate convexity defects  # ← KEY INNOVATION
    5. If max_defect > 15% of radius → it's a ring!

def is_white_dominant_object(image):
    """Detect white objects using HSV color space"""
    1. Check if ring-shaped first (exclude false positives)
    2. Convert to HSV, detect white regions (S < 60, V > 180)
    3. Check center region white ratio
    4. If center > 50% white → it's a white object!

def remove_background(image):
    """Main wrapper"""
    1. Detect object type (white / ring / normal)
    2. Adjust rembg parameters (threshold, alpha matting)
    3. Call rembg ← THIS DOES 95% OF THE WORK
    4. Return result
```

---

## 📦 Installation

```bash
pip install rembg pillow opencv-python numpy
```

**Download this repository:**
```bash
git clone https://github.com/xisheng687/rembg-enhanced.git
cd rembg-enhanced
```

---

## 🔧 Usage

### Basic Usage (One-Liner)

```python
from rembg_enhanced import remove_background

# Simple one-liner
result = remove_background('input.jpg', 'output.png')
print(f"Success: {result['success']}")
print(f"Time: {result['processing_time']}s")
```

### Advanced Usage

```python
from rembg_enhanced import RembgEnhanced

enhancer = RembgEnhanced()

# Custom parameters
result = enhancer.remove_background(
    input_path='product.jpg',
    output_path='product_nobg.png',
    model='u2net',              # or 'u2netp', 'u2net_human_seg', 'isnet-general-use'
    alpha_matting=True,         # Better edges (slower)
    post_process_mask=True      # Smoother edges
)

if result['success']:
    print(f"✅ Saved to: {result['output_path']}")
    print(f"⏱️  Processed in: {result['processing_time']}s")
else:
    print(f"❌ Error: {result['error']}")
```

---

## 🧪 Test Results

Tested on 19 images across 4 categories:

| Category | Test Cases | Success Rate | Examples |
|----------|------------|--------------|----------|
| **White Objects** | 8 images | ✅ 100% (8/8) | Candles, lotus flowers, feathers, shells, vases, stones |
| **Ring Objects** | 1 image | ✅ 100% (1/1) | Pink crystal bracelet (hole removed) |
| **Colored Objects** | 8 images | ✅ 100% (8/8) | Roses, teacups, crystals, bottles |
| **Transparent Objects** | 2 images | ✅ 100% (2/2) | Crystal pendants with highlights preserved |
| **Overall** | **19 images** | **✅ 100%** | **Average: 1.99s per image** |

---

## 📊 Comparison

| Tool | White Objects | Ring Holes | Speed | Cost | Open Source |
|------|---------------|------------|-------|------|-------------|
| **rembg-enhanced** | ✅ Protected | ✅ Removed | ~2s | Free | MIT |
| rembg (vanilla) | ❌ Deleted | ❌ Remain | ~2s | Free | MIT |
| Remove.bg | ⚠️ Partial | ✅ Removed | ~1s | $9-39/mo | ❌ |
| Photoshop Manual | ✅ Perfect | ✅ Perfect | ~5min | $20/mo | ❌ |

---

## 🎓 Use Cases

### 1. E-commerce Product Photography
- **White products**: Candles, ceramics, home goods (30-40% of SKUs)
- **Jewelry**: Rings, bracelets, earrings (high-value items)
- **Requirement**: Amazon/eBay require white/transparent backgrounds

### 2. AI-Generated Images
- **Midjourney/DALL-E**: Often generate white objects
- **Need**: Transparent backgrounds for compositing

### 3. Content Creation
- **Marketing**: Product cutouts for ads
- **Social Media**: Clean backgrounds for posts
- **Print**: Catalog preparation

---

## 🙏 Acknowledgments

### Core Dependencies (We Stand on the Shoulders of Giants)

1. **[rembg](https://github.com/danielgatis/rembg)** (MIT License) by Daniel Gatis
   - **The star of the show** - does 95% of the background removal work
   - Based on U2-Net deep learning model (21,000+ GitHub stars)
   - **Without this, our project wouldn't exist**

2. **[OpenCV](https://opencv.org/)** (Apache 2.0)
   - Convex hull and contour analysis algorithms
   - HSV color space conversions

3. **[Pillow](https://python-pillow.org/)** (HPND License)
   - Image I/O and manipulation

4. **[NumPy](https://numpy.org/)** (BSD License)
   - Numerical operations on image arrays

### Inspiration Sources

- **Problem discovery**: rembg GitHub Issues [#541](https://github.com/danielgatis/rembg/issues/541), [#382](https://github.com/danielgatis/rembg/issues/382)
- **Algorithm inspiration**: OpenCV's [Convex Hull Tutorial](https://docs.opencv.org/4.x/d7/d1d/tutorial_hull.html)
- **AI assistance**: Claude AI (Anthropic) for code generation and debugging

---

## 💡 Our Contribution (Being Honest)

We wrote approximately **120 lines of algorithmic logic**:

| Component | Lines | Purpose |
|-----------|-------|---------|
| `is_ring_shaped_object()` | ~60 | Convex hull defects detection |
| `is_white_dominant_object()` | ~50 | HSV-based white object detection |
| Parameter adjustment | ~10 | Adaptive rembg parameter tuning |
| **Total original code** | **~120** | Our actual contribution |

**The innovation is NOT the code volume** - it's the **idea** of applying convex hull defects (finger-counting algorithm) to background removal.

---

## 📝 License

MIT License - same as rembg

**Important**: While our code is original, this project would not exist without rembg.

Please consider ⭐ starring both repos:
- **[rembg](https://github.com/danielgatis/rembg)** - the foundation (95% of the work)
- **[rembg-enhanced](https://github.com/xisheng687/rembg-enhanced)** - our small enhancement (5%)

---

## 🤝 Contributing

Contributions welcome! This project is also a learning example of AI-assisted programming.

**Ideas for improvement:**
- [ ] Batch processing support
- [ ] Command-line interface (CLI)
- [ ] Docker container
- [ ] More edge case tests
- [ ] Performance optimization
- [ ] Support for more rembg models (isnet-general-use, etc.)

---

## 📮 Contact & Support

- **Issues**: [GitHub Issues](https://github.com/xisheng687/rembg-enhanced/issues)
- **Discussions**: [GitHub Discussions](https://github.com/xisheng687/rembg-enhanced/discussions)
- **Original rembg**: [danielgatis/rembg](https://github.com/danielgatis/rembg)

---

## 🌟 Star History

If this helps you, please consider starring ⭐ both:

1. **[rembg](https://github.com/danielgatis/rembg)** - the amazing foundation
2. **This repo** - our small enhancement for edge cases

---

**Made with 💡 by a non-programmer + Claude AI**

*This project demonstrates that with AI assistance, anyone can solve real technical problems - even without traditional programming skills.*

---

## 🔗 See Also

- [rembg](https://github.com/danielgatis/rembg) - The core library (⭐ 21k+ stars)
- [rembg Issues #541](https://github.com/danielgatis/rembg/issues/541) - White background problem
- [rembg Issues #382](https://github.com/danielgatis/rembg/issues/382) - White object detection
- [OpenCV Convex Hull](https://docs.opencv.org/4.x/d7/d1d/tutorial_hull.html) - Algorithm reference
