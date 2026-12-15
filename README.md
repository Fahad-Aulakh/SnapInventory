# SnapInventory

Turn a photograph into a checked inventory list you can download. In this three-hour introductory lab for BS Artificial Intelligence at SEECS, NUST, you wire a pretrained object detector into a Python web app, test your code, and deploy it online.

**[Open the lab handout (`LAB.md`) →](LAB.md)**

Everything runs in your browser with GitHub Codespaces and deploys to Streamlit Community Cloud—no local setup, webcam, API key, or paid plan is required. The pretrained model and sample photos are included.

![SnapInventory detecting office equipment such as chairs, monitors, a keyboard, books, and a potted plant in the main sample photo.](docs/completed-example.png)

---

## Project submission

*Students: complete this section after deploying your app (see Section 7 of `LAB.md`). Answer the three questions in your own words (1–2 lines each) without using AI tools.*

- **Live app:** *(paste your `https://...streamlit.app` link here)*

### Confidence threshold experiment

1. **Using the `Office equipment` sample photo, choose two confidence settings that produce different inventory results. What settings did you choose, and how did the detected objects and their counts change?**
   *Write your 1–2 line answer here.*
I tested a low setting like 0.20 and a high setting (like 0.70). At 0.20, the app found more items including uncertain guesses, while at 0.70 the total count dropped because it only kept items it was very sure about.
2. **Which function you implemented controls this behaviour, and how does it decide which detections to keep?**
   *Write your 1–2 line answer here.*
The detect_objects (or filter_detections) function controls this behavior. It checks each item's confidence score and only keeps detections that are equal to or higher than the chosen threshold number.
3. **In a real warehouse, store, or lab inventory system, what practical problem could happen if this threshold were set too low or too high?**
   *Write your 1–2 line answer here.*
If set too low, the system will count fake items or background clutter as real stock, leading to false inventory numbers. If set too high, it will miss real items that are slightly blurry or hidden, making it look like items are out of stock when they are actually there.
Required URL:
https://snapinventory-umn3yjafa7auyddgkav7kz.streamlit.app/