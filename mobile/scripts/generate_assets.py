import math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

# Scale factor for supersampling (render at high resolution, then downsample with Lanczos)
SS = 3

def create_gradient_radial(width, height, center_x, center_y, radius, inner_color, outer_color):
    """Creates a radial gradient RGBA image."""
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    # Create radial map
    for y in range(height):
        dy = y - center_y
        for x in range(width):
            dx = x - center_x
            dist = math.sqrt(dx * dx + dy * dy)
            t = min(1.0, dist / radius)
            # smoothstep
            t = t * t * (3 - 2 * t)
            r = int(inner_color[0] * (1 - t) + outer_color[0] * t)
            g = int(inner_color[1] * (1 - t) + outer_color[1] * t)
            b = int(inner_color[2] * (1 - t) + outer_color[2] * t)
            a = int(inner_color[3] * (1 - t) + outer_color[3] * t)
            img.putpixel((x, y), (r, g, b, a))
    return img

def create_linear_gradient_box(width, height, color1, color2, angle_deg=45):
    """Creates a 2D linear gradient between color1 and color2."""
    img = Image.new("RGBA", (width, height))
    angle_rad = math.radians(angle_deg)
    cos_a = math.cos(angle_rad)
    sin_a = math.sin(angle_rad)
    
    # Range of projections
    corners = [(0, 0), (width, 0), (0, height), (width, height)]
    projs = [x * cos_a + y * sin_a for x, y in corners]
    min_p, max_p = min(projs), max(projs)
    diff_p = max_p - min_p if max_p != min_p else 1.0

    # Draw gradient lines or build pixel array
    # Faster: build an image using a line or mesh
    import numpy as np
    y_coords, x_coords = np.mgrid[0:height, 0:width]
    proj = x_coords * cos_a + y_coords * sin_a
    t = (proj - min_p) / diff_p
    t = np.clip(t, 0.0, 1.0)
    
    r = (color1[0] * (1 - t) + color2[0] * t).astype(np.uint8)
    g = (color1[1] * (1 - t) + color2[1] * t).astype(np.uint8)
    b = (color1[2] * (1 - t) + color2[2] * t).astype(np.uint8)
    a = (color1[3] * (1 - t) + color2[3] * t).astype(np.uint8) if len(color1) > 3 else np.full_like(r, 255)
    
    rgba = np.stack([r, g, b, a], axis=-1)
    return Image.fromarray(rgba, "RGBA")

def draw_pill(draw, x, y0, y1, width, color):
    """Draws a vertical pill / capsule."""
    r = width / 2.0
    # Top arc
    draw.pieslice([x - r, y0 - r, x + r, y0 + r], 180, 360, fill=color)
    # Bottom arc
    draw.pieslice([x - r, y1 - r, x + r, y1 + r], 0, 180, fill=color)
    # Middle rect
    draw.rectangle([x - r, y0, x + r, y1], fill=color)

def draw_squircle_badge(size, badge_w, badge_h, rx, start_color=(135, 73, 237, 255), end_color=(233, 46, 160, 255)):
    """Draws a squircle badge with gradient and soundwave bars."""
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    bx0 = (size - badge_w) / 2
    by0 = (size - badge_h) / 2
    bx1 = bx0 + badge_w
    by1 = by0 + badge_h
    
    # 1. Gradient for badge
    grad = create_linear_gradient_box(size, size, start_color, end_color, angle_deg=35)
    
    # 2. Mask for rounded rect
    mask = Image.new("L", (size, size), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rounded_rectangle([bx0, by0, bx1, by1], radius=rx, fill=255)
    
    # Composite badge onto canvas
    canvas.paste(grad, (0, 0), mask)
    
    # 3. Add subtle inner border / sheen
    border_mask = Image.new("L", (size, size), 0)
    b_draw = ImageDraw.Draw(border_mask)
    border_thickness = int(max(2, badge_w * 0.02))
    b_draw.rounded_rectangle([bx0, by0, bx1, by1], radius=rx, fill=255)
    b_draw.rounded_rectangle([bx0 + border_thickness, by0 + border_thickness, bx1 - border_thickness, by1 - border_thickness], radius=max(1, rx - border_thickness), fill=0)
    
    border_grad = create_linear_gradient_box(size, size, (255, 255, 255, 120), (255, 255, 255, 25), angle_deg=45)
    canvas.paste(border_grad, (0, 0), border_mask)
    
    # 4. Sound wave bars inside badge
    # Bars normalized heights: [0.22, 0.65, 1.0, 0.55, 0.22]
    # Spanning across badge width
    bar_width = badge_w * 0.08
    bar_spacing = badge_w * 0.155
    cx = size / 2.0
    cy = size / 2.0
    
    max_bar_half_h = badge_h * 0.31
    bar_height_factors = [0.25, 0.66, 1.0, 0.55, 0.25]
    
    draw = ImageDraw.Draw(canvas)
    for i, factor in enumerate(bar_height_factors):
        bx = cx + (i - 2) * bar_spacing
        half_h = max_bar_half_h * factor
        draw_pill(draw, bx, cy - half_h, cy + half_h, bar_width, (255, 255, 255, 255))
        
    return canvas

def make_glow(badge_img, blur_radius, glow_color=(200, 60, 220, 180)):
    """Creates a neon bloom/glow around the badge."""
    w, h = badge_img.size
    alpha = badge_img.split()[3]
    glow = Image.new("RGBA", (w, h), glow_color)
    glow_img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    glow_img.paste(glow, (0, 0), alpha)
    # Blur
    glow_blurred = glow_img.filter(ImageFilter.GaussianBlur(blur_radius))
    return glow_blurred

def generate_all():
    print("Generating Sonic Ledger assets...")
    import os
    os.makedirs("mobile/assets", exist_ok=True)
    
    # -------------------------------------------------------------
    # 1. ICON.PNG (1024 x 1024)
    # -------------------------------------------------------------
    size = 1024 * SS
    icon_img = Image.new("RGBA", (size, size), (7, 7, 19, 255)) # #070713
    
    # Ambient background glow in center
    bg_glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    bg_draw = ImageDraw.Draw(bg_glow)
    bg_draw.ellipse([size * 0.15, size * 0.15, size * 0.85, size * 0.85], fill=(135, 73, 237, 75))
    bg_glow = bg_glow.filter(ImageFilter.GaussianBlur(150 * SS))
    icon_img = Image.alpha_composite(icon_img, bg_glow)
    
    # Badge
    badge_w = int(size * 0.68)
    badge_h = int(size * 0.68)
    rx = int(badge_w * 0.28) # Squircle rounded radius
    badge = draw_squircle_badge(size, badge_w, badge_h, rx)
    
    # Outer neon glow
    glow1 = make_glow(badge, 40 * SS, (220, 70, 200, 140))
    glow2 = make_glow(badge, 15 * SS, (140, 60, 255, 180))
    
    icon_img = Image.alpha_composite(icon_img, glow1)
    icon_img = Image.alpha_composite(icon_img, glow2)
    icon_img = Image.alpha_composite(icon_img, badge)
    
    # Downsample
    final_icon = icon_img.resize((1024, 1024), Image.Resampling.LANCZOS)
    final_icon.save("mobile/assets/icon.png", "PNG")
    print("Saved mobile/assets/icon.png (1024x1024)")
    
    # -------------------------------------------------------------
    # 2. ANDROID ADAPTIVE ICON BACKGROUND (512 x 512)
    # -------------------------------------------------------------
    bg_size = 512 * SS
    bg_img = Image.new("RGBA", (bg_size, bg_size), (7, 7, 19, 255)) # #070713
    # Subtle dark purple nebula in center
    nebula = Image.new("RGBA", (bg_size, bg_size), (0, 0, 0, 0))
    n_draw = ImageDraw.Draw(nebula)
    n_draw.ellipse([bg_size * 0.1, bg_size * 0.1, bg_size * 0.9, bg_size * 0.9], fill=(35, 18, 55, 255))
    nebula = nebula.filter(ImageFilter.GaussianBlur(60 * SS))
    bg_img = Image.alpha_composite(bg_img, nebula)
    
    final_bg = bg_img.resize((512, 512), Image.Resampling.LANCZOS)
    final_bg.save("mobile/assets/android-icon-background.png", "PNG")
    print("Saved mobile/assets/android-icon-background.png (512x512)")
    
    # -------------------------------------------------------------
    # 3. ANDROID ADAPTIVE ICON FOREGROUND (512 x 512)
    # -------------------------------------------------------------
    # In Android adaptive icons, safe zone is inner circle of diameter 330/512 = 64%.
    # Badge size should be ~60% of total canvas to avoid any launcher clipping!
    fg_size = 512 * SS
    badge_fg_w = int(fg_size * 0.58)
    badge_fg_h = int(fg_size * 0.58)
    rx_fg = int(badge_fg_w * 0.28)
    badge_fg = draw_squircle_badge(fg_size, badge_fg_w, badge_fg_h, rx_fg)
    
    fg_canvas = Image.new("RGBA", (fg_size, fg_size), (0, 0, 0, 0))
    glow_fg = make_glow(badge_fg, 18 * SS, (200, 60, 220, 130))
    fg_canvas = Image.alpha_composite(fg_canvas, glow_fg)
    fg_canvas = Image.alpha_composite(fg_canvas, badge_fg)
    
    final_fg = fg_canvas.resize((512, 512), Image.Resampling.LANCZOS)
    final_fg.save("mobile/assets/android-icon-foreground.png", "PNG")
    print("Saved mobile/assets/android-icon-foreground.png (512x512)")
    
    # -------------------------------------------------------------
    # 4. ANDROID ADAPTIVE ICON MONOCHROME (512 x 512)
    # -------------------------------------------------------------
    # For Android 13 themed icons: pure white shape on transparent background
    mono_canvas = Image.new("RGBA", (fg_size, fg_size), (0, 0, 0, 0))
    m_draw = ImageDraw.Draw(mono_canvas)
    bx0 = (fg_size - badge_fg_w) / 2
    by0 = (fg_size - badge_fg_h) / 2
    bx1 = bx0 + badge_fg_w
    by1 = by0 + badge_fg_h
    m_draw.rounded_rectangle([bx0, by0, bx1, by1], radius=rx_fg, fill=(255, 255, 255, 255))
    
    # Cut out sound waves so the background shows through
    cut_mask = Image.new("L", (fg_size, fg_size), 255)
    cut_draw = ImageDraw.Draw(cut_mask)
    bar_width = badge_fg_w * 0.08
    bar_spacing = badge_fg_w * 0.155
    cx = fg_size / 2.0
    cy = fg_size / 2.0
    max_bar_half_h = badge_fg_h * 0.31
    bar_height_factors = [0.25, 0.66, 1.0, 0.55, 0.25]
    for i, factor in enumerate(bar_height_factors):
        bx = cx + (i - 2) * bar_spacing
        half_h = max_bar_half_h * factor
        draw_pill(cut_draw, bx, cy - half_h, cy + half_h, bar_width, 0)
        
    mono_alpha = Image.new("L", (fg_size, fg_size), 0)
    mono_draw_a = ImageDraw.Draw(mono_alpha)
    mono_draw_a.rounded_rectangle([bx0, by0, bx1, by1], radius=rx_fg, fill=255)
    # Combine cut mask
    import numpy as np
    a_arr = np.array(mono_alpha)
    c_arr = np.array(cut_mask)
    comb = np.minimum(a_arr, c_arr)
    mono_final_img = Image.new("RGBA", (fg_size, fg_size), (255, 255, 255, 255))
    mono_final_img.putalpha(Image.fromarray(comb))
    
    final_mono = mono_final_img.resize((512, 512), Image.Resampling.LANCZOS)
    final_mono.save("mobile/assets/android-icon-monochrome.png", "PNG")
    print("Saved mobile/assets/android-icon-monochrome.png (512x512)")
    
    # -------------------------------------------------------------
    # 5. SPLASH SCREEN (1024 x 1024)
    # -------------------------------------------------------------
    # In Android 12+, the splash icon is centered within a circular mask
    # of radius ~320px (out of 512px half-width).
    # We position the badge and "sonicledger." brand text so that the entire
    # composition fits comfortably inside this central safe circle (radius <= 300px).
    splash_size = 1024 * SS
    splash_canvas = Image.new("RGBA", (splash_size, splash_size), (0, 0, 0, 0))
    
    # Badge: width 340 * SS, height 340 * SS
    badge_sp_w = int(320 * SS)
    badge_sp_h = int(320 * SS)
    rx_sp = int(badge_sp_w * 0.28)
    badge_sp = draw_squircle_badge(splash_size, badge_sp_w, badge_sp_h, rx_sp)
    
    # Shift badge upwards slightly so badge + text are centered vertically as a unit
    badge_shift_y = -int(42 * SS)
    badge_shifted = Image.new("RGBA", (splash_size, splash_size), (0, 0, 0, 0))
    badge_shifted.paste(badge_sp, (0, badge_shift_y), badge_sp)
    
    glow_sp1 = make_glow(badge_shifted, 45 * SS, (220, 60, 200, 160))
    glow_sp2 = make_glow(badge_shifted, 18 * SS, (135, 73, 237, 220))
    
    splash_canvas = Image.alpha_composite(splash_canvas, glow_sp1)
    splash_canvas = Image.alpha_composite(splash_canvas, glow_sp2)
    splash_canvas = Image.alpha_composite(splash_canvas, badge_shifted)
    
    # Typography: "sonicledger."
    try:
        font_bold = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", int(50 * SS))
        font_light = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", int(50 * SS))
    except Exception:
        font_bold = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", int(50 * SS))
        font_light = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", int(50 * SS))
        
    sp_draw = ImageDraw.Draw(splash_canvas)
    
    # Text right below the badge
    text_y = splash_size / 2.0 + (badge_sp_h / 2.0) + badge_shift_y + int(24 * SS)
    
    w_sonic = sp_draw.textlength("sonic", font=font_bold)
    w_ledger = sp_draw.textlength("ledger", font=font_light)
    w_dot = sp_draw.textlength(".", font=font_bold)
    total_brand_w = w_sonic + w_ledger + w_dot
    
    start_x = (splash_size - total_brand_w) / 2.0
    sp_draw.text((start_x, text_y), "sonic", font=font_bold, fill=(255, 255, 255, 255))
    sp_draw.text((start_x + w_sonic, text_y), "ledger", font=font_light, fill=(245, 240, 255, 245))
    sp_draw.text((start_x + w_sonic + w_ledger, text_y), ".", font=font_bold, fill=(230, 123, 220, 255))
    
    final_splash = splash_canvas.resize((1024, 1024), Image.Resampling.LANCZOS)
    final_splash.save("mobile/assets/splash-icon.png", "PNG")
    print("Saved mobile/assets/splash-icon.png (1024x1024)")
    
    # -------------------------------------------------------------
    # 6. FAVICON.PNG (192 x 192)
    # -------------------------------------------------------------
    final_favicon = final_icon.resize((192, 192), Image.Resampling.LANCZOS)
    final_favicon.save("mobile/assets/favicon.png", "PNG")
    print("Saved mobile/assets/favicon.png (192x192)")

if __name__ == "__main__":
    generate_all()
