"""Upscaler agent: sharpen a Wan 2.2 clip (832x480) to 1664x960 with Real-ESRGAN
realesr-animevideov3 (SRVGGNetCompact, 4x net run on CPU, resized to 2x).

Usage: python upscale.py in.mp4 out.mp4 [--weights realesr-animevideov3.pth]
"""
import argparse, os, subprocess, sys, time
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F


class SRVGGNetCompact(nn.Module):
    def __init__(self, num_in_ch=3, num_out_ch=3, num_feat=64, num_conv=16, upscale=4):
        super().__init__()
        self.upscale = upscale
        self.body = nn.ModuleList([nn.Conv2d(num_in_ch, num_feat, 3, 1, 1), nn.PReLU(num_parameters=num_feat)])
        for _ in range(num_conv):
            self.body.append(nn.Conv2d(num_feat, num_feat, 3, 1, 1))
            self.body.append(nn.PReLU(num_parameters=num_feat))
        self.body.append(nn.Conv2d(num_feat, num_out_ch * upscale * upscale, 3, 1, 1))
        self.upsampler = nn.PixelShuffle(upscale)

    def forward(self, x):
        out = x
        for layer in self.body:
            out = layer(out)
        out = self.upsampler(out)
        return out + F.interpolate(x, scale_factor=self.upscale, mode="nearest")


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,r_frame_rate", "-of", "csv=p=0", path],
                       capture_output=True, text=True, check=True).stdout.strip().split(",")
    return int(r[0]), int(r[1]), r[2]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp"); ap.add_argument("out")
    ap.add_argument("--weights", default=os.path.join(os.path.dirname(__file__), "realesr-animevideov3.pth"))
    ap.add_argument("--scale", type=float, default=2.0)
    a = ap.parse_args()
    torch.set_num_threads(os.cpu_count() or 4)
    net = SRVGGNetCompact()
    sd = torch.load(a.weights, map_location="cpu")
    net.load_state_dict(sd.get("params", sd), strict=True)
    net.eval()
    w, h, fps = probe(a.inp)
    ow, oh = int(w * a.scale) // 2 * 2, int(h * a.scale) // 2 * 2
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", a.inp, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{ow}x{oh}", "-r", fps, "-i", "-", "-i", a.inp, "-map", "0:v", "-map", "1:a?",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
                            "-c:a", "copy", a.out], stdin=subprocess.PIPE)
    n, t0 = 0, time.time()
    with torch.inference_mode():
        while True:
            buf = dec.stdout.read(w * h * 3)
            if len(buf) < w * h * 3:
                break
            x = torch.from_numpy(np.frombuffer(buf, np.uint8).reshape(h, w, 3).copy()).permute(2, 0, 1)[None].float() / 255
            y = net(x).clamp(0, 1)
            y = F.interpolate(y, size=(oh, ow), mode="bicubic", align_corners=False).clamp(0, 1)
            enc.stdin.write((y[0].permute(1, 2, 0).numpy() * 255 + 0.5).astype(np.uint8).tobytes())
            n += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    print(f"upscaled {n} frames {w}x{h} -> {ow}x{oh} in {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
