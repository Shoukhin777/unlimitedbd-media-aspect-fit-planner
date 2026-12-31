# Media Aspect Fit Planner

Work out the size and position to fit a video or picture into another frame, with bars or with cropping.

**Created and owned by Shoukhin.** Python 3.10 or later, standard library only. Works offline.

Put a wide video into an upright one, or the other way round, without stretching it. You get the size, the position, and a ready filter for ffmpeg.

    python tool.py example.json

The example fits a 1920 x 1080 video into a 1080 x 1920 Short:

```json
{
  "width": 1080,
  "height": 608,
  "x": 0,
  "y": 656,
  "bars": "top and bottom",
  "ffmpeg_filter": "scale=1080:608,pad=1080:1920:0:656,setsar=1"
}
```

Use the filter like this:

    ffmpeg -i in.mp4 -vf "scale=1080:608,pad=1080:1920:0:656,setsar=1" out.mp4

## The file

```json
{
  "width": 1920,
  "height": 1080,
  "target_width": 1080,
  "target_height": 1920
}
```

- `mode`: `fit` keeps the whole picture and adds bars. `fill` covers the frame and crops. The default is `fit`.
- `multiple_of`: sizes and positions are kept to this multiple. The default is 2, because most video encoders refuse odd sizes.

`fill` also tells you how much of the picture is lost, so you can decide before you render.

## Limits

It expects square pixels. The shape can change by less than one step of `multiple_of`. It only calculates: it does not open or change any video.

## Tests

    python -m unittest -v

The tests run on Linux and Windows with Python 3.10 and 3.13.

## License

MIT

#media #python #opensource #unlimitedbdlabs #automation #observability
