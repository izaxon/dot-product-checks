"""Run after probe.py. Check the generator, symmetry, controls and saved results."""
import json
import numpy as np
from probe import Flow, HERE, reference, probe


def generator():
    # Test the actual FFT derivative away from the carrier, with no wave solver.
    n, m = 96, 16
    f = Flow(n, 0., [0., 0.])
    base = np.zeros((n, n), complex)
    base[1, 0], base[-1, 0] = 1j, -1j
    base[0, 1], base[0, -1] = -1j, 1j
    for x, y in [(m, m), (m+2, m-3), (m-3, m+1)]:
        a = np.zeros_like(base)
        a[y, x] = .2+.7j
        a[-y, -x] = a[y, x].conjugate()
        der = (f.rhs(base+a)-f.rhs(base-a))/(2*m)
        expected = np.zeros_like(a)
        for dx, dy, rate in [(0, 1, x), (0, -1, x), (1, 0, y), (-1, 0, y)]:
            v = 1j*(rate/m)*(1-1/(x*x+y*y))*a[y, x]
            expected[y+dy, x+dx] = v
            expected[-y-dy, -x-dx] = v.conjugate()
        np.testing.assert_allclose(der, expected, atol=1e-13, rtol=0)


def checks():
    generator()
    rows = json.loads((HERE/'results.json').read_text())
    assert len(rows) == 19
    for row in rows:
        assert row['invariant_drift'] < 1e-9
        assert len(row['samples']) == 4
        for s in row['samples']:
            assert 0 <= s['outside'] and 0 <= s['reference_tail']
            assert abs(s['error']-s['passive_error']) <= s['flow_passive_gap'] + 1e-12
            w = reference(row['dim'], row['source'], s['tau'], 128)
            np.testing.assert_allclose(np.sum(abs(w)**2), 1., atol=1e-13, rtol=0)
            np.testing.assert_allclose(np.sum(abs(w[:, 0])**2), s['wave_axis'],
                                       atol=s['reference_tail']+1e-13, rtol=0)
    final = [r['samples'][-1] for r in rows]
    e = np.array([s['error'] for s in final])
    assert [r['m'] for r in rows[:8]] == [8,16,32,64]*2
    assert np.allclose(e[:3]/e[1:4], 4, rtol=.025)
    assert np.allclose(e[4:7]/e[5:8], 2, rtol=.025)
    assert final[10]['axis'] < .0001 and final[13]['axis'] > .65
    assert e[14] > 1 and np.max(abs(e[15:18]-e[6])) < 1e-7
    assert e[18] > 3*e[7] and final[18]['tau'] == 2
    assert final[3]['passive_error'] < 1e-6
    assert final[7]['flow_passive_gap'] < .001
    # Fresh run in addition to checks of the stored data.
    test = probe(8, 2)
    np.testing.assert_allclose(test['samples'][-1]['error'], e[4], rtol=1e-8)
    print('PASS: generator, 19 runs, reference, phase, controls and repeat')


if __name__ == '__main__':
    checks()
