"""One noisy reading for unseen q values. Calibrate on a disjoint signed grid."""
from design import fit
from probe import np,sys,json,root,run

def forecast(zero,sub):
    theta=np.array([0.,10**-4.5,1e-4])
    train=np.arange(0,11)*.05
    test=(np.arange(10)+.5)*.05
    q=np.r_[train,test]
    signed=(q[:,None]*[1,-1]).ravel()
    mask=np.repeat(np.arange(len(q))<len(train),2)
    order=np.flatnonzero(mask)[np.argsort(signed[mask])]
    order=order[np.r_[True,np.diff(signed[order])>0]]
    r=run(zero,'echo',theta=theta,amps=q,sub=sub)
    fitrun=run(zero,'fit',theta=theta,amps=q,sub=sub,coeff=fit(zero,sub))
    J,X=np.array(r['J']),np.array(r['X'])
    assert np.array_equal(J,np.array(fitrun['J']))
    # Forecast the counterfactual displacement, with no probe and the same wait.
    target=X[0,~mask]
    passive=np.mean(X[0,order])
    result=dict(q=signed[~mask].tolist(),target=target.tolist(),passive=passive,
                knots=signed[order].tolist(),calibration=X[0,order].tolist(),rows=[])
    for i in [1,2]:
        signal=J[i,~mask]
        calibration=J[i,order]
        assert np.all(np.diff(calibration)>0)
        for sigma in [0.,1e-6,1e-5]:
            # Deterministic equal-probability quadrature over Gaussian readout noise.
            from statistics import NormalDist
            z=np.array([NormalDist().inv_cdf((j+.5)/4096) for j in range(4096)])
            measured=signal[:,None]+sigma*z
            qhat=np.interp(measured,calibration,signed[order])
            xhat=np.interp(measured,calibration,X[0,order])
            def rms(a):return float(np.sqrt(np.mean(a**2)))
            row=dict(theta=theta[i],sigma=sigma,signal=signal.tolist(),response=calibration.tolist(),
                     qRMSE=rms(qhat-signed[~mask,None]),xRMSE=rms(xhat-target[:,None]),
                     passiveRMSE=rms(target-passive),sign=float(np.mean(qhat*signed[~mask,None]>0)),
                     echoShift=rms(X[i,~mask]-target),fitShift=rms(np.array(fitrun['X'])[i,~mask]-target))
            result['rows'].append(row)
            print(r['n'],*[f'{row[k]:.6g}' for k in ['theta','sigma','qRMSE','xRMSE','passiveRMSE','sign','echoShift','fitShift']])
    return result

if __name__=='__main__':
    sub=int(sys.argv[1])
    out={n:forecast(n=='32',sub) for n in ('32','30')}
    (root/f'prediction{sub}.json').write_text(json.dumps(out,allow_nan=False,separators=(',',':')))
