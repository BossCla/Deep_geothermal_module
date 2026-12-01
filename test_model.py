import math
from model import answers,feedback,parse_number,stock,pump
from visuals import blank_pdf

def test_thermal():
    a=answers(); assert a['t_50_3']==162; assert a['flux']==125

def test_hip():
    a=answers(); assert math.isclose(a['hip_gwh'],237157,rel_tol=.0001)
    assert math.isclose(a['hip_gwh'],a['hip_rock']+a['hip_fluid'])
    assert math.isclose(a['rec'],a['hip_gwh']*.1)

def test_sensitivity():
    a=answers(); assert a['pess']<a['rec']<a['opt']; assert math.isclose(a['h_high'],a['rec']*1.5)
    assert math.isclose(a['opt'],99994,rel_tol=.001)

def test_hydraulics():
    a=answers(); assert math.isclose(a['p_th'],30.21,rel_tol=.001)
    assert math.isclose(a['pump_100'],.547,rel_tol=.002)
    assert math.isclose(pump(20)/pump(100),5)
    assert a['max_doublets']==3 and a['n_energy']==1 and a['n_peak']==3

def test_li():
    a=answers(); assert math.isclose(a['li_ext'],331.776); assert math.isclose(a['dle_e'],1.65888)

def test_feedback():
    assert feedback('103',100)=='green' and feedback('115',100)=='amber' and feedback('116',100)=='red'
    assert feedback('2,9',3,True)=='red' and feedback('3',3,True)=='green'
    assert feedback('',100)=='blank' and feedback('NaN',100)=='invalid'
    assert parse_number('1,23 × 10^9')==1.23e9 and parse_number('1 234,5')==1234.5

def test_pdf(): assert blank_pdf().startswith(b'%PDF')
