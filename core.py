def fields(data, required, optional=()):
    if not isinstance(data, dict):
        raise ValueError("the file must hold a JSON object")
    missing, extra = set(required) - set(data), set(data) - set(required) - set(optional)
    if missing:
        raise ValueError("missing: " + ", ".join(sorted(missing)))
    if extra:
        raise ValueError("unknown: " + ", ".join(sorted(map(str, extra))))


def near(top, bottom, step):
    """top / bottom, rounded to the nearest multiple of step, in whole numbers only."""
    return max(step, (2 * top + bottom * step) // (2 * bottom * step) * step)


def evaluate(data):
    sizes = ["width", "height", "target_width", "target_height"]
    fields(data, sizes, ["mode", "multiple_of"])
    for name in sizes:
        if type(data[name]) is not int or not 1 <= data[name] <= 100000:
            raise ValueError(f"{name} must be a whole number of pixels from 1 to 100000")
    w, h, tw, th = (data[name] for name in sizes)
    mode, step = data.get("mode", "fit"), data.get("multiple_of", 2)
    if mode not in ("fit", "fill"):
        raise ValueError("mode must be 'fit' or 'fill'")
    if type(step) is not int or not 1 <= step <= 64 or tw % step or th % step:
        raise ValueError("multiple_of must be 1 to 64 and must divide the target size")
    wide = w * th >= tw * h  # the source is at least as wide in shape as the target
    if wide == (mode == "fit"):
        new_w, new_h = tw, near(tw * h, w, step)
    else:
        new_w, new_h = near(th * w, h, step), th
    x, y = abs(tw - new_w) // 2 // step * step, abs(th - new_h) // 2 // step * step
    if mode == "fit":
        size, bars = f"{tw}:{th}", "none" if (new_w, new_h) == (tw, th) else "top and bottom" if new_h < th else "left and right"
        return {"width": new_w, "height": new_h, "x": x, "y": y, "bars": bars, "ffmpeg_filter": f"scale={new_w}:{new_h},pad={size}:{x}:{y},setsar=1"}
    lost = 1 - tw * th / (new_w * new_h)
    return {"width": new_w, "height": new_h, "crop_x": x, "crop_y": y, "cropped_percent": round(100 * lost, 1),
            "ffmpeg_filter": f"scale={new_w}:{new_h},crop={tw}:{th}:{x}:{y},setsar=1"}
