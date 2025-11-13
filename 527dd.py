import os
import pandas as pd
import pymysql
from sqlalchemy import create_engine
from datetime import datetime
from datetime import timedelta
from datetime import date
from time import process_time
import shutil
from envelopes import Envelope, GMailSMTP

#connection module
print('Establishing Connection ')
cnx = create_engine('mysql+pymysql://tester:testing123@192.168.225.2/mes_x527')  
print('Connection Established ')
cnxt = process_time()
print(cnxt)

#timestamp module
print('Preparing Time Module ') 
now = datetime.now()

start_shift = now.replace(hour=7, minute=0, second=0, microsecond=0) - timedelta(days=3)
end_shift = now.replace(hour=6, minute=59, second=59, microsecond=0) - timedelta(days=2)
d2d = start_shift.date()
print('Generating data from ' + str(start_shift) + ' until ' + str(end_shift))

#define filepath
# outputpath = r'C:\\Users\\Administrator\\Desktop\\527Hourly\\'
outputpath = r'D:\\Daily Data\\'
fdparent =end_shift.strftime("%y%m%d")+' V527 Daily Tester Data'
fdpath= os.path.join(outputpath,fdparent)
fdml1 = end_shift.strftime("%y%m%d")+' Mainline Tester Data'
fdamp1 = end_shift.strftime("%y%m%d")+' AMP Tester Data'
fdmb1 = end_shift.strftime("%y%m%d")+' MB Tester Data'
fdml = os.path.join(fdpath,fdml1)
fdamp= os.path.join(fdpath,fdamp1)
fdmb= os.path.join(fdpath,fdmb1)
os.makedirs(fdpath)
os.makedirs(fdml)
os.makedirs(fdamp)
os.makedirs(fdmb)
fpt = process_time()
print("Filepath Creation: ",fpt - cnxt)
tfiles =fdpath+'.zip'

#define dataframe mainline
actt = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527actt where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
digt = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527digt where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
ewit = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527ewit where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
hflt = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527hflt where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
hipt = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527hipt where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
lbot = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527lbot where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
lcdt = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527lcdt where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
osct = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527osct where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
paft = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527paft where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
pcvt = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527pcvt where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
rcrt = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527rcrt where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
selt = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527selt where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
wg2t = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527wg2t where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
workstation = pd.read_sql('SELECT  * FROM mes_x527.menu_g_workstation', cnx)
wip= pd.read_sql('SELECT  * FROM mes_x527.menu_c_wip_main_line', cnx)
dpn_ml = pd.read_sql('SELECT  * FROM mes_x527.menu_a_dyson_part_number_main_line', cnx)
wo_ml = pd.read_sql('SELECT  * FROM mes_x527.menu_b_work_order_main_line', cnx)
ratingplate = pd.read_sql('SELECT * FROM mes_x527.menu_c_rating_plate', cnx)
dfmlt = process_time()
print("ML df creation :",dfmlt-fpt)

#define dataframe amp
print('AMP Dataframe Creation ')
tcot = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527tcot where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
wimt = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527wimt where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
aret = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527aret where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
workstation = pd.read_sql('SELECT  * FROM mes_x527.menu_g_workstation', cnx)
wip_aa= pd.read_sql('SELECT  * FROM mes_x527.menu_c_wip_amp_assy', cnx)
dpn_aa = pd.read_sql('SELECT  * FROM mes_x527.menu_a_dyson_part_number_amp_assy', cnx)
wo_aa = pd.read_sql('SELECT  * FROM mes_x527.menu_b_work_order_amp_assy', cnx)
print('amp dataframe loaded ')
dfaat = process_time()
print("AA df creation :",dfaat-dfmlt)

#define dataframe motorbucket
print('Motor Bucket Dataframe Creation ')
spmt = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527spmt where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
skit = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527skit where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
gwgt = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527gwgt where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
mgmt = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527mgmt where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
mibt = pd.read_sql('SELECT  * FROM mes_x527.menu_e_autotestresult_v527mibt where m_serial_number != "" and m_datetime between "'+str(start_shift)+ '" and "'+str(end_shift)+'"', cnx)
wip_mb= pd.read_sql('SELECT  * FROM mes_x527.menu_c_wip_motor_bucket', cnx)
dpn_mb = pd.read_sql('SELECT  * FROM mes_x527.menu_a_dyson_part_number_motor_bucket', cnx)
wo_mb = pd.read_sql('SELECT  * FROM mes_x527.menu_b_work_order_motor_bucket', cnx)
print('Motor Bucket dataframe loaded ')
dfmbt = process_time()
print("mb df creation :",dfmbt-dfaat)


print('Merging Dataframe ')
#merge  mainline core
actt1 =actt.merge(wip, how='left', left_on=actt['m_serial_number'].str.upper(), right_on='wip_number')
actt2 =actt1.merge(wo_ml, how='left',left_on ='wo_ml_id',right_on='wo_id')
actt3 =actt2.merge(dpn_ml, how='left',left_on='wo_dpn_ml_id',right_on='dpn_id')
actt4 = actt3.merge(ratingplate, how='left', left_on=actt['m_serial_number'].str.upper(),right_on='rp_wip')
actt5=actt4.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

digt1 =digt.merge(wip, how='left', left_on=digt['m_serial_number'].str.upper(), right_on='wip_number')
digt2 =digt1.merge(wo_ml, how='left',left_on ='wo_ml_id',right_on='wo_id')
digt3 =digt2.merge(dpn_ml, how='left',left_on='wo_dpn_ml_id',right_on='dpn_id')
digt4 = digt3.merge(ratingplate, how='left', left_on=digt['m_serial_number'].str.upper(),right_on='rp_wip')
digt5=digt4.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

ewit1 =ewit.merge(wip, how='left', left_on=ewit['m_serial_number'].str.upper(), right_on='wip_number')
ewit2 =ewit1.merge(wo_ml, how='left',left_on ='wo_ml_id',right_on='wo_id')
ewit3 =ewit2.merge(dpn_ml, how='left',left_on='wo_dpn_ml_id',right_on='dpn_id')
ewit4 = ewit3.merge(ratingplate, how='left', left_on=ewit['m_serial_number'].str.upper(),right_on='rp_wip')
ewit5=ewit4.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

hflt1 =hflt.merge(wip, how='left', left_on=hflt['m_serial_number'].str.upper(), right_on='wip_number')
hflt2 =hflt1.merge(wo_ml, how='left',left_on ='wo_ml_id',right_on='wo_id')
hflt3 =hflt2.merge(dpn_ml, how='left',left_on='wo_dpn_ml_id',right_on='dpn_id')
hflt4 = hflt3.merge(ratingplate, how='left', left_on=hflt['m_serial_number'].str.upper(),right_on='rp_wip')
hflt5=hflt4.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

hipt1 =hipt.merge(wip, how='left', left_on=hipt['m_serial_number'].str.upper(), right_on='wip_number')
hipt2 =hipt1.merge(wo_ml, how='left',left_on ='wo_ml_id',right_on='wo_id')
hipt3 =hipt2.merge(dpn_ml, how='left',left_on='wo_dpn_ml_id',right_on='dpn_id')
hipt4 = hipt3.merge(ratingplate, how='left', left_on=hipt['m_serial_number'].str.upper(),right_on='rp_wip')
hipt5=hipt4.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

lbot1 =lbot.merge(wip, how='left', left_on=lbot['m_serial_number'].str.upper(), right_on='wip_number')
lbot2 =lbot1.merge(wo_ml, how='left',left_on ='wo_ml_id',right_on='wo_id')
lbot3 =lbot2.merge(dpn_ml, how='left',left_on='wo_dpn_ml_id',right_on='dpn_id')
lbot4 = lbot3.merge(ratingplate, how='left', left_on=lbot['m_serial_number'].str.upper(),right_on='rp_wip')
lbot5=lbot4.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

lcdt1 =lcdt.merge(wip, how='left', left_on=lcdt['m_serial_number'].str.upper(), right_on='wip_number')
lcdt2 =lcdt1.merge(wo_ml, how='left',left_on ='wo_ml_id',right_on='wo_id')
lcdt3 =lcdt2.merge(dpn_ml, how='left',left_on='wo_dpn_ml_id',right_on='dpn_id')
lcdt4 = lcdt3.merge(ratingplate, how='left', left_on=lcdt['m_serial_number'].str.upper(),right_on='rp_wip')
lcdt5=lcdt4.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

osct1 =osct.merge(wip, how='left', left_on=osct['m_serial_number'].str.upper(), right_on='wip_number')
osct2 =osct1.merge(wo_ml, how='left',left_on ='wo_ml_id',right_on='wo_id')
osct3 =osct2.merge(dpn_ml, how='left',left_on='wo_dpn_ml_id',right_on='dpn_id')
osct4 = osct3.merge(ratingplate, how='left', left_on=osct['m_serial_number'].str.upper(),right_on='rp_wip')
osct5=osct4.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

paft1 =paft.merge(wip, how='left', left_on=paft['m_serial_number'].str.upper(), right_on='wip_number')
paft2 =paft1.merge(wo_ml, how='left',left_on ='wo_ml_id',right_on='wo_id')
paft3 =paft2.merge(dpn_ml, how='left',left_on='wo_dpn_ml_id',right_on='dpn_id')
paft4 = paft3.merge(ratingplate, how='left', left_on=paft['m_serial_number'].str.upper(),right_on='rp_wip')
paft5=paft4.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

pcvt1 =pcvt.merge(wip, how='left', left_on=pcvt['m_serial_number'].str.upper(), right_on='wip_number')
pcvt2 =pcvt1.merge(wo_ml, how='left',left_on ='wo_ml_id',right_on='wo_id')
pcvt3 =pcvt2.merge(dpn_ml, how='left',left_on='wo_dpn_ml_id',right_on='dpn_id')
pcvt4 = pcvt3.merge(ratingplate, how='left', left_on=pcvt['m_serial_number'].str.upper(),right_on='rp_wip')
pcvt5=pcvt4.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

rcrt1 =rcrt.merge(wip, how='left', left_on=rcrt['m_serial_number'].str.upper(), right_on='wip_number')
rcrt2 =rcrt1.merge(wo_ml, how='left',left_on ='wo_ml_id',right_on='wo_id')
rcrt3 =rcrt2.merge(dpn_ml, how='left',left_on='wo_dpn_ml_id',right_on='dpn_id')
rcrt4 = rcrt3.merge(ratingplate, how='left', left_on=rcrt['m_serial_number'].str.upper(),right_on='rp_wip')
rcrt5=rcrt4.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

selt1 =selt.merge(wip, how='left', left_on=selt['m_serial_number'].str.upper(), right_on='wip_number')
selt2 =selt1.merge(wo_ml, how='left',left_on ='wo_ml_id',right_on='wo_id')
selt3 =selt2.merge(dpn_ml, how='left',left_on='wo_dpn_ml_id',right_on='dpn_id')
selt4 = selt3.merge(ratingplate, how='left', left_on=selt['m_serial_number'].str.upper(),right_on='rp_wip')
selt5=selt4.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

wg2t1 =wg2t.merge(wip, how='left', left_on=wg2t['m_serial_number'].str.upper(), right_on='wip_number')
wg2t2 =wg2t1.merge(wo_ml, how='left',left_on ='wo_ml_id',right_on='wo_id')
wg2t3 =wg2t2.merge(dpn_ml, how='left',left_on='wo_dpn_ml_id',right_on='dpn_id')
wg2t4 = wg2t3.merge(ratingplate, how='left', left_on=wg2t['m_serial_number'].str.upper(),right_on='rp_wip')
wg2t5=wg2t4.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')
mmlt = process_time()
print("ML Data Merge :",mmlt-dfmbt)

#merge  ampassy core
tcot1 =tcot.merge(wip_aa, how='left', left_on=tcot['m_serial_number'].str.upper(), right_on='wip_number')
tcot2 =tcot1.merge(wo_aa, how='left',left_on ='wo_aa_id',right_on='wo_id')
tcot3 =tcot2.merge(dpn_aa, how='left',left_on='wo_dpn_aa_id',right_on='dpn_id')
tcot4 =tcot3.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

wimt1 =wimt.merge(wip_aa, how='left', left_on=wimt['m_serial_number'].str.upper(), right_on='wip_number')
wimt2 =wimt1.merge(wo_aa, how='left',left_on ='wo_aa_id',right_on='wo_id')
wimt3 =wimt2.merge(dpn_aa, how='left',left_on='wo_dpn_aa_id',right_on='dpn_id')
wimt4 =wimt3.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

aret1 =aret.merge(wip_aa, how='left', left_on=aret['m_serial_number'].str.upper(), right_on='wip_number')
aret2 =aret1.merge(wo_aa, how='left',left_on ='wo_aa_id',right_on='wo_id')
aret3 =aret2.merge(dpn_aa, how='left',left_on='wo_dpn_aa_id',right_on='dpn_id')
aret4 =aret3.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')
maat = process_time()
print("AA Data Merge :",maat-mmlt)

#merge  motorbucket core
spmt1 =spmt.merge(wip_mb, how='left', left_on=spmt['m_serial_number'].str.upper(), right_on='wip_number')
spmt2 =spmt1.merge(wo_mb, how='left',left_on ='wo_mb_id',right_on='wo_id')
spmt3 =spmt2.merge(dpn_mb, how='left',left_on='wo_dpn_mb_id',right_on='dpn_id')
spmt4 =spmt3.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

skit1 =skit.merge(wip_mb, how='left', left_on=skit['m_serial_number'].str.upper(), right_on='wip_number')
skit2 =skit1.merge(wo_mb, how='left',left_on ='wo_mb_id',right_on='wo_id')
skit3 =skit2.merge(dpn_mb, how='left',left_on='wo_dpn_mb_id',right_on='dpn_id')
skit4 =skit3.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

gwgt1 =gwgt.merge(wip_mb, how='left', left_on=gwgt['m_serial_number'].str.upper(), right_on='wip_number')
gwgt2 =gwgt1.merge(wo_mb, how='left',left_on ='wo_mb_id',right_on='wo_id')
gwgt3 =gwgt2.merge(dpn_mb, how='left',left_on='wo_dpn_mb_id',right_on='dpn_id')
gwgt4 =gwgt3.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

mgmt1 =mgmt.merge(wip_mb, how='left', left_on=mgmt['m_serial_number'].str.upper(), right_on='wip_number')
mgmt2 =mgmt1.merge(wo_mb, how='left',left_on ='wo_mb_id',right_on='wo_id')
mgmt3 =mgmt2.merge(dpn_mb, how='left',left_on='wo_dpn_mb_id',right_on='dpn_id')
mgmt4 =mgmt3.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')

mibt1 =mibt.merge(wip_mb, how='left', left_on=mibt['m_serial_number'].str.upper(), right_on='wip_number')
mibt2 =mibt1.merge(wo_mb, how='left',left_on ='wo_mb_id',right_on='wo_id')
mibt3 =mibt2.merge(dpn_mb, how='left',left_on='wo_dpn_mb_id',right_on='dpn_id')
mibt4 =mibt3.merge(workstation,how='left', left_on='m_station_name',right_on='machine_name')
mmbt = process_time()
print("MB Data Merge :",mmbt-maat)
print('Merge Completed ')

#select and display mergedcolumn mainline
print('Creating Dataframe ')
V527acttdf = actt5[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','rp_rating_plate','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7',	'm_dms_8',	'm_dms_9',	'm_dms_10',	'm_dms_11',	'm_dms_12',	'm_dms_13',	'm_dms_14',	'm_dms_15',	'm_dms_16',	'm_dms_17',	'm_dms_18',	'm_dms_19',	'm_dms_20',	'm_dms_21',	'm_dms_22',	'm_dms_23',	'm_dms_24',	'm_dms_25',	'm_dms_26',	'm_dms_27',	'm_dms_28',	'm_dms_29',	'm_dms_30',	'm_dms_31',	'm_dms_32',	'm_dms_33',	'm_dms_34',	'm_dms_35',	'm_dms_36',	'm_dms_37',	'm_dms_38',	'm_dms_39',	'm_dms_40',	'm_dms_41',	'm_dms_42',	'm_dms_43',	'm_dms_44',	'm_dms_45',	'm_dms_46',	'm_dms_47',	'm_dms_48',	'm_dms_49',	'm_dms_50',	'm_dms_51',	'm_dms_52',	'm_dms_53',	'm_dms_54',	'm_dms_55',	'm_dms_56',	'm_dms_57',	'm_dms_58',	'm_dms_59',	'm_dms_60',	'm_dms_61',	'm_dms_62',	'm_dms_63',	'm_dms_64',	'm_dms_65',	'm_dms_66',	'm_dms_67',	'm_dms_68',	'm_dms_69',	'm_dms_70',	'm_dms_71',	'm_dms_72',	'm_dms_73',	'm_dms_74',	'm_dms_75',	'm_dms_76',	'm_dms_77',	'm_dms_78',	'm_dms_79',	'm_dms_80',	'm_dms_81',	'm_dms_82',	'm_dms_83',	'm_dms_84',	'm_dms_85',	'm_dms_86',	'm_dms_87',	'm_dms_88',	'm_dms_89',	'm_dms_90',	'm_dms_91',	'm_dms_92',	'm_dms_93',	'm_dms_94',	'm_dms_95',	'm_dms_96',	'm_dms_97',	'm_dms_98',	'm_dms_99',	'm_dms_100',	'm_dms_101',	'm_dms_102',	'm_dms_103']]

V527digtdf = digt5[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','rp_rating_plate','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7',	'm_dms_8',	'm_dms_9',	'm_dms_10',	'm_dms_11',	'm_dms_12',	'm_dms_13',	'm_dms_14',	'm_dms_15',	'm_dms_16',	'm_dms_17',	'm_dms_18',	'm_dms_19',	'm_dms_20',	'm_dms_21',	'm_dms_22',	'm_dms_23',	'm_dms_24',	'm_dms_25',	'm_dms_26',	'm_dms_27',	'm_dms_28',	'm_dms_29',	'm_dms_30',	'm_dms_31',	'm_dms_32',	'm_dms_33',	'm_dms_34',	'm_dms_35',	'm_dms_36',	'm_dms_37',	'm_dms_38',	'm_dms_39',	'm_dms_40',	'm_dms_41',	'm_dms_42',	'm_dms_43',	'm_dms_44']]

V527ewitdf = ewit5[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','rp_rating_plate','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7',	'm_dms_8',	'm_dms_9',	'm_dms_10',	'm_dms_11',	'm_dms_12']]

V527hfltdf = hflt5[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','rp_rating_plate','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7']]

V527hiptdf = hipt5[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','rp_rating_plate','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2']]

V527lbotdf = lbot5[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','rp_rating_plate','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7',	'm_dms_8',	'm_dms_9',	'm_dms_10',	'm_dms_11',	'm_dms_12',	'm_dms_13',	'm_dms_14',	'm_dms_15',	'm_dms_16',	'm_dms_17',	'm_dms_18',	'm_dms_19',	'm_dms_20',	'm_dms_21',	'm_dms_22',	'm_dms_23',	'm_dms_24',	'm_dms_25',	'm_dms_26',	'm_dms_27',	'm_dms_28',	'm_dms_29',	'm_dms_30',	'm_dms_31',	'm_dms_32',	'm_dms_33',	'm_dms_34',	'm_dms_35']]

V527lcdtdf = lcdt5[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','rp_rating_plate','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2']]

V527osctdf = osct5[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','rp_rating_plate','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7',	'm_dms_8',	'm_dms_9',	'm_dms_10',	'm_dms_11',	'm_dms_12',	'm_dms_13',	'm_dms_14',	'm_dms_15',	'm_dms_16',	'm_dms_17',	'm_dms_18',	'm_dms_19',	'm_dms_20',	'm_dms_21',	'm_dms_22',	'm_dms_23',	'm_dms_24',	'm_dms_25',	'm_dms_26',	'm_dms_27',	'm_dms_28',	'm_dms_29',	'm_dms_30',	'm_dms_31',	'm_dms_32',	'm_dms_33',	'm_dms_34',	'm_dms_35']]

V527paftdf = paft5[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','rp_rating_plate','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7',	'm_dms_8',	'm_dms_9',	'm_dms_10',	'm_dms_11',	'm_dms_12',	'm_dms_13',	'm_dms_14',	'm_dms_15',	'm_dms_16',	'm_dms_17',	'm_dms_18',	'm_dms_19',	'm_dms_20',	'm_dms_21',	'm_dms_22',	'm_dms_23',	'm_dms_24',	'm_dms_25',	'm_dms_26',	'm_dms_27',	'm_dms_28',	'm_dms_29',	'm_dms_30',	'm_dms_31',	'm_dms_32',	'm_dms_33',	'm_dms_34',	'm_dms_35',	'm_dms_36',	'm_dms_37',	'm_dms_38',	'm_dms_39',	'm_dms_40',	'm_dms_41',	'm_dms_42',	'm_dms_43',	'm_dms_44',	'm_dms_45',	'm_dms_46',	'm_dms_47',	'm_dms_48',	'm_dms_49',	'm_dms_50',	'm_dms_51',	'm_dms_52',	'm_dms_53',	'm_dms_54',	'm_dms_55',	'm_dms_56',	'm_dms_57',	'm_dms_58',	'm_dms_59',	'm_dms_60',	'm_dms_61',	'm_dms_62',	'm_dms_63',	'm_dms_64',	'm_dms_65',	'm_dms_66',	'm_dms_67',	'm_dms_68',	'm_dms_69',	'm_dms_70',	'm_dms_71',	'm_dms_72',	'm_dms_73']]

V527pcvtdf = pcvt5[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','rp_rating_plate','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7',	'm_dms_8',	'm_dms_9',	'm_dms_10',	'm_dms_11',	'm_dms_12',	'm_dms_13',	'm_dms_14',	'm_dms_15',	'm_dms_16',	'm_dms_17',	'm_dms_18',	'm_dms_19',	'm_dms_20',	'm_dms_21',	'm_dms_22',	'm_dms_23']]

V527rcrtdf = rcrt5[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','rp_rating_plate','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7',	'm_dms_8',	'm_dms_9',	'm_dms_10',	'm_dms_11',	'm_dms_12',	'm_dms_13',	'm_dms_14',	'm_dms_15',	'm_dms_16',	'm_dms_17',	'm_dms_18',	'm_dms_19',	'm_dms_20',	'm_dms_21',	'm_dms_22',	'm_dms_23',	'm_dms_24',	'm_dms_25',	'm_dms_26',	'm_dms_27',	'm_dms_28',	'm_dms_29',	'm_dms_30',	'm_dms_31']]

V527seltdf = selt5[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','rp_rating_plate','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7',	'm_dms_8',	'm_dms_9',	'm_dms_10',	'm_dms_11',	'm_dms_12',	'm_dms_13',	'm_dms_14',	'm_dms_15',	'm_dms_16',	'm_dms_17',	'm_dms_18',	'm_dms_19',	'm_dms_20',	'm_dms_21',	'm_dms_22',	'm_dms_23',	'm_dms_24']]

V527wg2tdf = wg2t5[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','rp_rating_plate','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4']]
compmlt = process_time()
print("ML Selection :",compmlt-mmbt)

#select and display mergedcolumn amp
V527tcotdf = tcot4[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7',	'm_dms_8',	'm_dms_9',	'm_dms_10',	'm_dms_11',	'm_dms_12',	'm_dms_13',	'm_dms_14',	'm_dms_15',	'm_dms_16',	'm_dms_17',	'm_dms_18',	'm_dms_19',	'm_dms_20',	'm_dms_21']]

V527wimtdf = wimt4[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7',	'm_dms_8',	'm_dms_9',	'm_dms_10',	'm_dms_11',	'm_dms_12',	'm_dms_13',	'm_dms_14',	'm_dms_15',	'm_dms_16',	'm_dms_17',	'm_dms_18',	'm_dms_19',	'm_dms_20',	'm_dms_21',	'm_dms_22',	'm_dms_23',	'm_dms_24']]

V527aretdf = aret4[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7',	'm_dms_8',	'm_dms_9',	'm_dms_10',	'm_dms_11',	'm_dms_12',	'm_dms_13',	'm_dms_14',	'm_dms_15',	'm_dms_16',	'm_dms_17',	'm_dms_18',	'm_dms_19',	'm_dms_20',	'm_dms_21',	'm_dms_22',	'm_dms_23',	'm_dms_24',	'm_dms_25',	'm_dms_26',	'm_dms_27',	'm_dms_28',	'm_dms_29',	'm_dms_30',	'm_dms_31',	'm_dms_32',	'm_dms_33',	'm_dms_34']]
compaat = process_time()
print("AA Selection :",compaat-compmlt)

#select and display mergedcolumn mb

V527spmtdf = spmt4[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3']]

V527skitdf = skit4[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7',	'm_dms_8',	'm_dms_9',	'm_dms_10',	'm_dms_11',	'm_dms_12',	'm_dms_13',	'm_dms_14',	'm_dms_15',	'm_dms_16',	'm_dms_17']]

V527gwgtdf = gwgt4[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3']]

V527mgmtdf = mgmt4[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7',	'm_dms_8',	'm_dms_9',	'm_dms_10',	'm_dms_11',	'm_dms_12']]

V527mibtdf = mibt4[['m_station_name','description','m_station_code','dpn_number','dpn_description','wo_number','m_serial_number','m_attempt_no','m_unpaired','m_overall_result','m_datetime','m_test_time','m_dms_1',	'm_dms_2',	'm_dms_3',	'm_dms_4',	'm_dms_5',	'm_dms_6',	'm_dms_7',	'm_dms_8',	'm_dms_9',	'm_dms_10',	'm_dms_11',	'm_dms_12',	'm_dms_13',	'm_dms_14',	'm_dms_15',	'm_dms_16',	'm_dms_17',	'm_dms_18',	'm_dms_19',	'm_dms_20',	'm_dms_21',	'm_dms_22',	'm_dms_23',	'm_dms_24',	'm_dms_25',	'm_dms_26',	'm_dms_27',	'm_dms_28',	'm_dms_29',	'm_dms_30',	'm_dms_31',	'm_dms_32',	'm_dms_33',	'm_dms_34',	'm_dms_35',	'm_dms_36',	'm_dms_37',	'm_dms_38',	'm_dms_39',	'm_dms_40',	'm_dms_41',	'm_dms_42',	'm_dms_43',	'm_dms_44',	'm_dms_45',	'm_dms_46',	'm_dms_47',	'm_dms_48',	'm_dms_49',	'm_dms_50',	'm_dms_51',	'm_dms_52',	'm_dms_53']]
compmbt = process_time()
print("MB Selection :",compmbt-compaat)
print('Dataframe Creation Completed ')

#Query ikut time module and drop duplicate
print('Querying ')
V527acttdpt= V527acttdf[V527acttdf['m_datetime'].between(start_shift, end_shift)]
V527actt= V527acttdpt.drop_duplicates()
V527digtdpt= V527digtdf[V527digtdf['m_datetime'].between(start_shift, end_shift)]
V527digt= V527digtdpt.drop_duplicates()
V527ewitdpt= V527ewitdf[V527ewitdf['m_datetime'].between(start_shift, end_shift)]
V527ewit= V527ewitdpt.drop_duplicates()
V527hfltdpt= V527hfltdf[V527hfltdf['m_datetime'].between(start_shift, end_shift)]
V527hflt= V527hfltdpt.drop_duplicates()
V527hiptdpt= V527hiptdf[V527hiptdf['m_datetime'].between(start_shift, end_shift)]
V527hipt= V527hiptdpt.drop_duplicates()
V527lbotdpt= V527lbotdf[V527lbotdf['m_datetime'].between(start_shift, end_shift)]
V527lbot= V527lbotdpt.drop_duplicates()
V527lcdtdpt= V527lcdtdf[V527lcdtdf['m_datetime'].between(start_shift, end_shift)]
V527lcdt= V527lcdtdpt.drop_duplicates()
V527osctdpt= V527osctdf[V527osctdf['m_datetime'].between(start_shift, end_shift)]
V527osct= V527osctdpt.drop_duplicates()
V527paftdpt= V527paftdf[V527paftdf['m_datetime'].between(start_shift, end_shift)]
V527paft= V527paftdpt.drop_duplicates()
V527pcvtdpt= V527pcvtdf[V527pcvtdf['m_datetime'].between(start_shift, end_shift)]
V527pcvt= V527pcvtdpt.drop_duplicates()
V527rcrtdpt= V527rcrtdf[V527rcrtdf['m_datetime'].between(start_shift, end_shift)]
V527rcrt= V527rcrtdpt.drop_duplicates()
V527seltdpt= V527seltdf[V527seltdf['m_datetime'].between(start_shift, end_shift)]
V527selt= V527seltdpt.drop_duplicates()
V527wg2tdpt= V527wg2tdf[V527wg2tdf['m_datetime'].between(start_shift, end_shift)]
V527wg2t= V527wg2tdpt.drop_duplicates()
qmlt = process_time()
print("ML Query :",qmlt-compmbt)

V527tcotdpt= V527tcotdf[V527tcotdf['m_datetime'].between(start_shift, end_shift)]
V527tcot= V527tcotdpt.drop_duplicates()
V527wimtdpt= V527wimtdf[V527wimtdf['m_datetime'].between(start_shift, end_shift)]
V527wimt= V527wimtdpt.drop_duplicates()
V527aretdpt= V527aretdf[V527aretdf['m_datetime'].between(start_shift, end_shift)]
V527aret= V527aretdpt.drop_duplicates()
qaat = process_time()
print("AA Query :",qaat-qmlt)

V527spmtdpt= V527spmtdf[V527spmtdf['m_datetime'].between(start_shift, end_shift)]
V527spmt= V527spmtdpt.drop_duplicates()
V527skitdpt= V527skitdf[V527skitdf['m_datetime'].between(start_shift, end_shift)]
V527skit= V527skitdpt.drop_duplicates()
V527gwgtdpt= V527gwgtdf[V527gwgtdf['m_datetime'].between(start_shift, end_shift)]
V527gwgt= V527gwgtdpt.drop_duplicates()
V527mgmtdpt= V527mgmtdf[V527mgmtdf['m_datetime'].between(start_shift, end_shift)]
V527mgmt= V527mgmtdpt.drop_duplicates()
V527mibtdpt= V527mibtdf[V527mibtdf['m_datetime'].between(start_shift, end_shift)]
V527mibt= V527mibtdpt.drop_duplicates()
qmbt = process_time()
print("MB Query :",qmbt-qaat)
print('Query Completed ')

#Write Module begin
#write to file mainline module
acttF = end_shift.strftime("%y%m%d")+' V527ACTT'+ '.csv'
V527actt.to_csv(os.path.join(fdml,acttF),index=False)

digtF = end_shift.strftime("%y%m%d")+' V527DIGT'+ '.csv'
V527digt.to_csv(os.path.join(fdml,digtF),index=False)

ewitF = end_shift.strftime("%y%m%d")+' V527EWIT'+ '.csv'
V527ewit.to_csv(os.path.join(fdml,ewitF),index=False)

hfltF = end_shift.strftime("%y%m%d")+' V527HFLT'+ '.csv'
V527hflt.to_csv(os.path.join(fdml,hfltF),index=False)

hiptF = end_shift.strftime("%y%m%d")+' V527HIPT'+ '.csv'
V527hipt.to_csv(os.path.join(fdml,hiptF),index=False)

lbotF = end_shift.strftime("%y%m%d")+' V527LBOT'+ '.csv'
V527lbot.to_csv(os.path.join(fdml,lbotF),index=False)

lcdtF = end_shift.strftime("%y%m%d")+' V527LCDT'+ '.csv'
V527lcdt.to_csv(os.path.join(fdml,lcdtF),index=False)

osctF = end_shift.strftime("%y%m%d")+' V527OSCT'+ '.csv'
V527osct.to_csv(os.path.join(fdml,osctF),index=False)

paftF = end_shift.strftime("%y%m%d")+' V527PAFT'+ '.csv'
V527paft.to_csv(os.path.join(fdml,paftF),index=False)

pcvtF = end_shift.strftime("%y%m%d")+' V527PCVT'+ '.csv'
V527pcvt.to_csv(os.path.join(fdml,pcvtF),index=False)

rcrtF = end_shift.strftime("%y%m%d")+' V527RCRT'+ '.csv'
V527rcrt.to_csv(os.path.join(fdml,rcrtF),index=False)

seltF = end_shift.strftime("%y%m%d")+' V527SELT'+ '.csv'
V527selt.to_csv(os.path.join(fdml,seltF),index=False)

wg2tF = end_shift.strftime("%y%m%d")+' V527WG2T'+ '.csv'
V527wg2t.to_csv(os.path.join(fdml,wg2tF),index=False)
mlwtft = process_time()
print("ML Writing To File :",mlwtft-qmbt)

#write to file amp module
print('Writing AMP ')
tcotF = end_shift.strftime("%y%m%d")+' V527TCOT'+ '.csv'
V527tcot.to_csv(os.path.join(fdamp,tcotF),index=False)

wimtF = end_shift.strftime("%y%m%d")+ ' V527WIMT'+'.csv'
V527wimt.to_csv(os.path.join(fdamp,wimtF),index=False)

aretF = end_shift.strftime("%y%m%d")+' V527ARET'+ '.csv'
V527aret.to_csv(os.path.join(fdamp,aretF),index=False)
print('Writing AMP Completed ')

#write to file MB module
print('Writing MB ')
spmtF = end_shift.strftime("%y%m%d")+ ' V527SPMT'+'.csv'
V527spmt.to_csv(os.path.join(fdmb,spmtF),index=False)

skitF = end_shift.strftime("%y%m%d")+' V527SKIT'+ '.csv'
V527skit.to_csv(os.path.join(fdmb,skitF),index=False)

gwgtF = end_shift.strftime("%y%m%d")+' V527GWGT'+'.csv'
V527gwgt.to_csv(os.path.join(fdmb,gwgtF),index=False)

mgmtF = end_shift.strftime("%y%m%d")+' V527MGMT'+ '.csv'
V527mgmt.to_csv(os.path.join(fdmb,mgmtF),index=False)

mibtF = end_shift.strftime("%y%m%d")+' V527MIBT'+ '.csv'
V527mibt.to_csv(os.path.join(fdmb,mibtF),index=False)
print('Writing MB Completed ')
mbwtft = process_time()
print("MB Writing To File :",mbwtft-mlwtft)

finalt = process_time()
print("Total Elapsed Time :",finalt-cnxt)

#zip module
print('zipping files')
shutil.make_archive(fdpath, 'zip', fdpath)

#email Module
isi= "Hi All, \n \nThis is requested MES Tester data [Not(Day shift) but both Day and Night Shift (Please dont confuse)] for "+str(start_shift)+" to " + str(end_shift)+"\n \nRegards \n \nMESTeam" 
mail_from = ('vsi18mes@gmail.com', 'MES Administrator')
#mail_to = [u'izzatahmad.work@gmail.com',u'alifhaikal@vs-i.com']
mail_to = [u'']
mail_cc = [u'']

smtp_server = 'smtp.googlemail.com'
user = 'vsi18mes@gmail.com'
passwd = ''

envelope = Envelope(
        from_addr=mail_from,
        to_addr=mail_to,
        cc_addr=mail_cc,
        subject='X527 MES '+ str(d2d)+' Tester Data',
		text_body =isi
)
envelope.add_attachment(tfiles)
print("begin to send: {}".format(tfiles))
envelope.send(smtp_server, login=user, password=passwd, tls=True)
