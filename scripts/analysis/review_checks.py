"""Show what a magnitude spectrum and a mono audition each discard."""
import argparse
import csv
import hashlib
from pathlib import Path

import numpy as np

from measure import SR, read, power, mono


def compare(source, dest):
    x = read(source)
    if x.shape[1] != 2 or not power(x) or not power(x.mean(1)):
        raise ValueError('Use a non-silent stereo 48 kHz PCM16 WAV with a nonzero mid.')
    m = x.mean(1)
    reference = abs(np.fft.rfft(m))
    rows = []
    for name, y in [('original', x), ('time_reversed', x[::-1]),
                    ('mid_copied_to_both', np.column_stack((m, m)))]:
        mid = y.mean(1)
        side = (y[:, 0]-y[:, 1])/2
        spectrum = abs(np.fft.rfft(mid))
        error = np.max(abs(spectrum-reference))/reference.max()
        rows.append(dict(variant=name, frames=len(y), mid_rms_dbfs=round(10*np.log10(power(mid)), 6),
                         mid_peak_sample=int(np.argmax(abs(mid))),
                         max_mid_difference=round(np.max(abs(mid-m)), 8),
                         max_fft_magnitude_error_relative=float(f'{error:.4g}'),
                         side_energy_pct=round(100*power(side)/power(y), 6),
                         mono_delta_db=round(mono(y), 6)))
        np.testing.assert_allclose(spectrum, reference, rtol=0, atol=1e-10*reference.max())
    assert rows[2]['max_mid_difference'] == 0
    print('Source SHA-256', hashlib.sha256(source.read_bytes()).hexdigest())
    with dest.open('x', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    args = p.parse_args()
    compare(args.source, args.output)
