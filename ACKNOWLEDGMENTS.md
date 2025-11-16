# Acknowledgments

This project wouldn't exist without the amazing work of many people and projects.

## 🌟 Core Technology Stack

### 1. rembg - The Foundation (95% of the work)

**[rembg](https://github.com/danielgatis/rembg)** by [Daniel Gatis](https://github.com/danielgatis)

- **License**: MIT
- **What it does**: Deep learning-based background removal using U2-Net
- **Our usage**: We call `rembg.remove()` for all actual background removal
- **Credit**: Without this library, our project would be impossible

**Please star the original repo**: https://github.com/danielgatis/rembg

### 2. OpenCV - Computer Vision Algorithms

**[OpenCV](https://opencv.org/)**

- **License**: Apache 2.0
- **What we use**:
  - `cv2.convexHull()` - Convex hull computation
  - `cv2.convexityDefects()` - Defect detection (KEY to our innovation)
  - `cv2.cvtColor()` - HSV color space conversion
  - `cv2.findContours()` - Contour detection
  - `cv2.inRange()` - Color range filtering

**Documentation**: https://docs.opencv.org/

### 3. Pillow - Image Processing

**[Pillow (PIL Fork)](https://python-pillow.org/)**

- **License**: HPND (Historic Permission Notice and Disclaimer)
- **What we use**: Image I/O, format conversion, basic manipulations

### 4. NumPy - Numerical Operations

**[NumPy](https://numpy.org/)**

- **License**: BSD
- **What we use**: Array operations on image data

## 💡 Algorithm Inspiration

### Convex Hull Defects Theory

**Original application**: Hand gesture recognition, finger counting

**Our innovation**: First application to background removal domain

**Learning resources**:
- [OpenCV Convex Hull Tutorial](https://docs.opencv.org/4.x/d7/d1d/tutorial_hull.html)
- [Convexity Defects Explained](https://theailearner.com/2020/11/09/convexity-defects-opencv/)
- Academic papers on hand gesture recognition using convexity defects

**The idea**:
- Solid objects (candles) have small convexity defects
- Ring-shaped objects (bracelets) have large convexity defects
- We can distinguish them programmatically!

### HSV Color Space

**Standard computer vision theory** for color detection

- **Why HSV**: Better for detecting white than RGB
- **Definition**: Hue-Saturation-Value color model
- **Our usage**: White = low saturation (S<60) + high value (V>180)

## 🐛 Problem Discovery

### GitHub Issues That Led Us Here

1. **[rembg Issue #541](https://github.com/danielgatis/rembg/issues/541)**
   - Title: "How I can remove all white background from image"
   - Problem: White objects being deleted
   - Community reactions: 250+ 👍
   - Status: Still open (as of 2025-01-13)

2. **[rembg Issue #382](https://github.com/danielgatis/rembg/issues/382)**
   - Title: "[BUG] output image is not good for images with white background"
   - Problem: Poor results with white subjects
   - Status: Still open

3. **[rembg Issue #374](https://github.com/danielgatis/rembg/issues/374)**
   - Problem: White clothing leaving shadows

**Our contribution**: We solve these edge cases with preprocessing logic

## 🤖 AI Assistance

### Claude (by Anthropic)

This entire project was created through collaboration between a non-programmer and Claude AI.

**What Claude did**:
- Researched the problem (analyzed GitHub issues)
- Proposed convex hull defects approach
- Wrote initial code implementations
- Debugged through V1 → V2 → V3 iterations
- Generated test cases
- Helped write documentation

**What the human did**:
- Identified the real-world problem (AI-generated images failing)
- Tested algorithms with actual images
- Validated results
- Made decisions on which approach to pursue

**This is an example of effective human-AI collaboration in software development.**

## 📚 Educational Resources We Used

### Computer Vision Fundamentals

- [OpenCV Python Tutorials](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html)
- [Understanding Convex Hull](https://docs.opencv.org/3.4/d7/d1d/tutorial_hull.html)
- Stack Overflow discussions on convexity defects

### Color Space Theory

- HSV color space Wikipedia
- Computer Vision color space conversions
- White color detection techniques

### Background Removal Techniques

- U2-Net paper and implementation
- Deep learning for salient object detection
- Alpha matting techniques

## 🙏 Thank You

To everyone who contributed to the open source ecosystem that made this possible:

- Daniel Gatis and rembg contributors
- OpenCV maintainers and community
- Pillow/PIL developers
- NumPy team
- Everyone who reported issues on rembg's GitHub
- Anthropic for creating Claude

## 📝 How to Cite

If you use this project in research or commercial applications, please cite:

```bibtex
@software{rembg_enhanced_2025,
  author = {Anonymous Non-Programmer with Claude AI},
  title = {rembg-enhanced: White Object Protection and Ring Hole Removal for rembg},
  year = {2025},
  url = {https://github.com/xisheng687/rembg-enhanced},
  note = {Built on top of rembg by Daniel Gatis}
}
```

**And please also cite the original rembg**:

```bibtex
@software{rembg_2021,
  author = {Daniel Gatis},
  title = {rembg: Remove Image Background},
  year = {2021},
  url = {https://github.com/danielgatis/rembg}
}
```

---

*If we have inadvertently forgotten to credit anyone, please open an issue and we'll add you immediately.*
