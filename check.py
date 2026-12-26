"""Wall compatibility, H. Hamam, MIT. Python 3.9 or newer, no dependencies."""
from math import pi, sin, cos, sqrt
from pathlib import Path
import csv

def certificate(left, center, right, angle, target, radius, reynolds, magnetic, bound, law=18):
    """angle in radians, derivatives in normalized x.
    law=18: stated boundary condition, Eq. (18). law=28: training penalty, Eq. (28),
    which carries an extra factor alpha in the velocity term."""
    a = angle
    mean = (left + right)/2
    delta = mean - center
    A, B = (magnetic-4)*a*a, -reynolds*a
    primitive = lambda f: A*f+B*f*f
    values = [primitive(-bound), primitive(bound)]
    if B and abs(A/(2*B)) <= bound:
        values.append(primitive(-A/(2*B)))
    tolerance = (max(values)-min(values))/4
    k = a if law == 28 else 1
    wanted = (-2*radius**2*target*sin(a)-2*k*mean*sin(2*a))/cos(2*a)
    traction = lambda slope: -(2*k*mean*sin(2*a)+cos(2*a)*slope)/(2*radius**2*sin(a))
    slopes = [2*delta-tolerance,2*delta+tolerance]
    return slopes, sorted(map(traction,slopes)), wanted, 6*max(0,abs(wanted-2*delta)-tolerance)

def reconstruct(a,n,data):
    """Integrate the first integral by RK4. Fit only center and right wall."""
    def run(constant):
        def force(f):
            return 6*a*a*f-0.1*a*f*f+constant
        f,v = data[10][1],0.
        out = [f]
        h = 1/n
        for i in range(n):
            k1 = force(f)
            v2 = v+h*k1/2
            k2 = force(f+h*v/2)
            v3 = v+h*k2/2
            k3 = force(f+h*v2/2)
            v4 = v+h*k3
            k4 = force(f+h*v3)
            f += h*(v+2*v2+2*v3+v4)/6
            v += h*(k1+2*k2+2*k3+k4)/6
            if (i+1)%(n//10)==0:
                out.append(f)
        return out,v
    c = data[10][1]
    lo = -6*a*a*c+0.1*a*c*c
    hi = lo+0.2
    for _ in range(52):
        mid = (lo+hi)/2
        out,v = run(mid)
        if out[-1] > data[-1][1]:
            hi=mid
        else:
            lo=mid
    assert abs(out[-1]-data[-1][1])<1e-11
    err=max(abs(out[i]-data[i+10][1]) for i in range(1,10))
    t=-(2*out[-1]*sin(2*a)+cos(2*a)*v)/(8*sin(a))
    t28=-(2*a*out[-1]*sin(2*a)+cos(2*a)*v)/(8*sin(a))
    return v,t,t28,err

def main():
    with Path(__file__).with_name('profile.csv').open() as inp:
        rows=list(csv.reader(inp))[1:]
    data=[list(map(float,r)) for r in rows]
    assert len(data)==21
    a=-pi/90
    for j in (1,2):
        endpoints = [data[i][j] for i in (0,10,20)]
        for angle in (a,-2):
            result=certificate(*endpoints,angle,.5,2,.1,10,1)
            print(('RK4' if j==1 else 'AG-QPSO'),'Eq. (18)',angle,result)
            if angle==a:
                assert result[3]>.15
            result28=certificate(*endpoints,angle,.5,2,.1,10,1,law=28)
            print(('RK4' if j==1 else 'AG-QPSO'),'Eq. (28)',angle,result28)
            if angle==a:
                assert result28[1][0]<.5<result28[1][1] and result28[3]==0
    for angle in (a,-2):
        for n in (100,400,1600):
            v,t,t28,err=reconstruct(angle,n,data)
            print('radians, steps, slope, traction Eq. (18), traction Eq. (28), max withheld error',angle,n,v,t,t28,err)
            if angle==a:
                assert err<4.1e-9 and abs(t-.3943300083)<1e-9 and abs(t28-.5)<2e-7
    # Constant exact solution, and the same solution with an imposed traction shift.
    const=.2
    exact=-2*const*cos(a)/4
    assert certificate(const,const,const,a,exact,2,.1,10,1)[3]==0
    assert certificate(const,const,const,a,exact+.1,2,.1,10,1)[3]>0
    print('Weighted wall penalty',32/45*(data[0][2]**2+data[-1][2]**2)/2)
    print('All checks passed.')

if __name__=='__main__':
    main()
