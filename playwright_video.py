
from pathlib import Path

from playwright.sync_api import sync_playwright

# Create video folder
video_folder = (
    Path(__file__).resolve().parent / "videos"
)

video_folder.mkdir(exist_ok=True)

with sync_playwright() as p:

    browser = p.chromium.launch(
        channel="chrome",
        headless=False
    )

    # Enable video recording
    context = browser.new_context(
        record_video_dir=str(video_folder)
    )

    page = context.new_page()

    page.goto("https://playwright.dev/")

    page.get_by_role(
        "link",
        name="Get started"
    ).click()

    print("Page title:", page.title())

    # Store video reference
    video = page.video

    # Close context to finish recording
    context.close()

    # Get recorded video path
    print("Video saved:", video.path())

    browser.close()