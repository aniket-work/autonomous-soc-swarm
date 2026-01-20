
from PIL import Image, ImageDraw, ImageFont
import random
import os

# Create images directory if not exists
os.makedirs("images", exist_ok=True)

WIDTH = 800
HEIGHT = 450
BG_COLOR = (30, 30, 30)
TEXT_COLOR = (0, 255, 0) # Terminal Green
WHITE = (255, 255, 255)
RED = (255, 50, 50)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)

frames = []

def create_base_frame():
    img = Image.new('RGB', (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)
    # Title bar
    draw.rectangle([0, 0, WIDTH, 30], fill=(50, 50, 50))
    draw.ellipse([10, 8, 24, 22], fill=(255, 95, 86)) # Red
    draw.ellipse([35, 8, 49, 22], fill=(255, 189, 46)) # Yellow
    draw.ellipse([60, 8, 74, 22], fill=(39, 201, 63)) # Green
    draw.text((WIDTH//2 - 50, 5), "Autonomous SOC", fill=(200, 200, 200))
    return img

def get_font(size=14):
    try:
        return ImageFont.truetype("/System/Library/Fonts/Monaco.ttf", size)
    except:
        return ImageFont.load_default()

font = get_font(14)
bold_font = get_font(18)

# Part 1: Terminal Typing
cmd = "python main.py"
current_text = "$ "
for i in range(len(cmd) + 1):
    frame = create_base_frame()
    draw = ImageDraw.Draw(frame)
    txt = current_text + cmd[:i] + ("_" if i < len(cmd) else "") # Cursor
    draw.text((10, 40), txt, font=font, fill=WHITE)
    frames.append(frame)

# Pause
for _ in range(5):
    frames.append(frame)

# Part 2: Running Output
logs = [
    "[INFO] Initializing Swarm Agents...",
    "[INFO] Network Agent: READY",
    "[INFO] Identity Agent: READY",
    "[INFO] ThreatIntel Agent: READY",
    "[INFO] Coordinator: LISTENING",
    "----------------------------------------",
    "[EVENT] 192.168.1.100 - SSH Login - Analyzing...",
    "   > Network: Suspicious (0.7)",
    "   > Identity: Malicious (Impossible Travel)",
    "   > Intel: Neutral",
    "   > VERDICT: CRITICAL -> BLOCK_IP",
    "[EVENT] 10.0.0.5 - API Call - Analyzing...",
    "   > Network: Safe",
    "   > Identity: Safe",
    "   > VERDICT: SAFE",
    "[EVENT] 172.16.0.22 - Port Scan - Analyzing...",
    "   > Network: Malicious",
    "   > VERDICT: WARNING -> LOG",
]

y_start = 60
visible_lines = []
for log_line in logs:
    visible_lines.append(log_line)
    if len(visible_lines) > 15:
        visible_lines.pop(0)
    
    frame = create_base_frame()
    draw = ImageDraw.Draw(frame)
    draw.text((10, 40), "$ python main.py", font=font, fill=WHITE)
    
    y = y_start
    for line in visible_lines:
        color = TEXT_COLOR
        if "CRITICAL" in line: color = RED
        if "WARNING" in line: color = YELLOW
        if "INFO" in line: color = CYAN
        draw.text((10, y), line, font=font, fill=color)
        y += 20
    
    frames.append(frame)
    if "VERDICT" in line: # Pause on verdicts
        for _ in range(3): frames.append(frame)


# Part 3: Transition to Dashboard
for i in range(10):
    bg_factor = int(30 + (225 * (i/10)))
    frame = Image.new('RGB', (WIDTH, HEIGHT), (bg_factor, bg_factor, bg_factor))
    frames.append(frame)

# Part 4: UI Dashboard
def create_dashboard_frame(processed, threats, blocked):
    img = Image.new('RGB', (WIDTH, HEIGHT), (240, 242, 245))
    draw = ImageDraw.Draw(img)
    
    # Header
    draw.rectangle([0, 0, WIDTH, 60], fill=(255, 255, 255))
    draw.text((20, 15), "ACME Security Dashboard", font=bold_font, fill=(0, 0, 0))
    
    # Cards
    draw.rectangle([20, 80, 250, 200], fill=(255, 255, 255), outline=(200, 200, 200))
    draw.text((40, 90), "Events Processed", font=font, fill=(100, 100, 100))
    draw.text((40, 120), str(processed), font=bold_font, fill=(0, 0, 0))

    draw.rectangle([270, 80, 500, 200], fill=(255, 255, 255), outline=(200, 200, 200))
    draw.text((290, 90), "Active Threats", font=font, fill=(100, 100, 100))
    draw.text((290, 120), str(threats), font=bold_font, fill=RED)
    
    draw.rectangle([520, 80, 750, 200], fill=(255, 255, 255), outline=(200, 200, 200))
    draw.text((540, 90), "IPs Blocked", font=font, fill=(100, 100, 100))
    draw.text((540, 120), str(blocked), font=bold_font, fill=(0, 0, 0))

    # Log Table
    draw.text((20, 230), "Recent Decisions", font=bold_font, fill=(0, 0, 0))
    y = 260
    draw.rectangle([20, 250, 750, 420], fill=(255, 255, 255))
    
    items = [
        ("192.168.1.100", "SSH Login", "BLOCKED", RED),
        ("10.0.0.5", "API Call", "ALLOWED", (0, 128, 0)),
        ("172.16.0.22", "Port Scan", "FLAGGED", YELLOW),
        ("192.168.1.55", "Data Exfil", "BLOCKED", RED)
    ]
    
    for ip, evt, dec, col in items:
        if y > 400: break
        draw.text((30, y), ip, font=font, fill=(50, 50, 50))
        draw.text((200, y), evt, font=font, fill=(50, 50, 50))
        draw.text((400, y), dec, font=font, fill=col)
        y += 30

    return img

# Animate Dashboard
processed = 1240
threats = 12
blocked = 8

for i in range(20):
    processed += random.randint(1, 5)
    if i % 5 == 0:
        threats += 1
        blocked += 1
    frame = create_dashboard_frame(processed, threats, blocked)
    frames.append(frame)

# Save
frames[0].save('images/title-animation.gif', save_all=True, append_images=frames[1:], duration=100, loop=0)
print("Saved images/title-animation.gif")
