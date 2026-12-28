# ACEMAGIC CHIPSEA RGB Control

`ace_chipse_rgb.py` controls the case lighting on ACEMAGIC mini PCs through the CHIPSEA embedded controller (EC). It requires Python 3, and write access to `/dev/port`.

The script has been tested only on an ACEMAGIC S3A with an Intel Core i5-13420H processor. It may also work on other Intel based mini PCs with a CHIPSEA EC.

## Usage

```bash
sudo python3 ace_chipse_rgb.py status
sudo python3 ace_chipse_rgb.py rainbow
sudo python3 ace_chipse_rgb.py breathe
sudo python3 ace_chipse_rgb.py color
sudo python3 ace_chipse_rgb.py auto
sudo python3 ace_chipse_rgb.py off
```

Running the script without an argument shows the current mode. `color` and `color-cycle` select the same effect.

The script accesses EC register `0xFC` directly without checking the board model. Use it only on your own risk.

The EC commands used by this script were reverse-engineered from ACEMAGIC’s Windows lighting app (LedControl_S3A_F3A.exe, version 1.0.0.5).
