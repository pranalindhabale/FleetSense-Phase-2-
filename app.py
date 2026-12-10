import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title='FleetSense | Demand Intelligence', page_icon='🚕', layout='wide')
CYAN='#22D3EE'; MUTED='#94A3B8'; PANEL='#111C30'
st.markdown('''<style>
.block-container {max-width: 1500px; padding-top: 2rem;}
[data-testid="stMetric"] {background:#111C30;border:1px solid #26364d;border-radius:14px;padding:18px;}
[data-testid="stMetricValue"] {color:#67e8f9;}
[data-testid="stSidebar"] {border-right:1px solid #26364d;}
</style>''', unsafe_allow_html=True)

@st.cache_data
def demo_data():
    rng=np.random.default_rng(42)
    start=pd.Timestamp.now(tz='America/New_York').floor('h').tz_localize(None)+pd.Timedelta(hours=1)
    hours=pd.date_range(start, periods=168, freq='h')
    frames=[]
    for d in range(1,5):
        for z in range(1,4):
            h=hours.hour.to_numpy()
            shape=0.35+0.8*np.exp(-((h-9)/3)**2)+1.2*np.exp(-((h-18)/4)**2)
            demand=np.maximum(0,np.rint((35+d*14+z*8)*shape*(1+0.15*(hours.dayofweek.to_numpy()>=4))+rng.normal(0,5,len(hours)))).astype(int)
            frames.append(pd.DataFrame({'timestamp':hours,'district':f'District {d:02d}','zone':f'Demo zone {d}-{z}','forecast':demand}))
    return pd.concat(frames,ignore_index=True)

def style(fig,height=350):
    fig.update_layout(template='plotly_dark',paper_bgcolor=PANEL,plot_bgcolor=PANEL,height=height,margin=dict(l=20,r=20,t=35,b=25),font=dict(color='#E2E8F0'),colorway=[CYAN,'#818CF8','#F59E0B','#34D399'],legend=dict(orientation='h',y=1.12))
    fig.update_xaxes(gridcolor='#26364d'); fig.update_yaxes(gridcolor='#26364d')
    return fig

raw=demo_data()
with st.sidebar:
    st.title('FleetSense 2.0')
    st.caption('DEMAND INTELLIGENCE / PHASE 02')
    page=st.radio('Navigation',['Overview','Hourly forecast','District analytics','Model performance','Data quality'])
    st.divider()
    district=st.selectbox('Delivery district',['All districts']+sorted(raw.district.unique().tolist()))
    subset=raw if district=='All districts' else raw[raw.district==district]
    zone=st.selectbox('Pickup zone',['All zones']+sorted(subset.zone.unique().tolist()))
    if zone!='All zones': subset=subset[subset.zone==zone]
    st.caption('Client: Saffron Lane Kitchens')
    st.warning('Prototype • synthetic data only')

st.caption('FLEETSENSE / FORECASTING & OPERATIONS')
st.title(page)
st.info('DEMO MODE — Synthetic forecasts and illustrative district mapping. No trained model or live API connected. Times shown as New York local clock labels.')
hourly=subset.groupby('timestamp',as_index=False).forecast.sum()
hourly['day']=hourly.timestamp.dt.strftime('%a %d %b')
hourly['hour']=hourly.timestamp.dt.hour
peak=hourly.loc[hourly.forecast.idxmax()]
if page in ['Overview','Hourly forecast']:
    a,b,c,d=st.columns(4)
    a.metric('7-day predicted trips',f'{hourly.forecast.sum():,}')
    b.metric('Average hourly demand',f'{hourly.forecast.mean():,.0f}')
    c.metric('Peak hourly demand',f'{peak.forecast:,}',help=str(peak.timestamp))
    d.metric('Forecast horizon',f'{len(hourly)} hours')
    st.subheader('Demand outlook')
    fig=px.area(hourly,x='timestamp',y='forecast',labels={'forecast':'Predicted trips','timestamp':'Forecast hour'})
    fig.update_traces(line_color=CYAN,fillcolor='rgba(34,211,238,0.14)')
    st.plotly_chart(style(fig,400),use_container_width=True)
    left,right=st.columns([1.4,1])
    with left:
        st.subheader('Demand intensity')
        heat=hourly.pivot_table(index='day',columns='hour',values='forecast').reindex(index=hourly.day.unique(),columns=range(24))
        fig=go.Figure(go.Heatmap(z=heat.values,x=list(range(24)),y=heat.index,colorscale=[[0,'#14233b'],[0.5,'#155e75'],[1,'#67e8f9']],hoverongaps=False))
        st.plotly_chart(style(fig),use_container_width=True)
    with right:
        st.subheader('Daily demand')
        daily=hourly.groupby('day',sort=False,as_index=False).forecast.sum()
        st.plotly_chart(style(px.bar(daily,x='day',y='forecast',labels={'forecast':'Trips','day':'Date'})),use_container_width=True)
    if page=='Hourly forecast':
        st.dataframe(hourly[['timestamp','forecast']],use_container_width=True,hide_index=True)
    st.download_button('Download selected hourly forecast (CSV)',hourly[['timestamp','forecast']].to_csv(index=False),'demo_hourly_forecast.csv','text/csv')
elif page=='District analytics':
    st.subheader('Demand by delivery district')
    totals=subset.groupby('district',as_index=False).forecast.sum()
    st.plotly_chart(style(px.bar(totals,x='district',y='forecast',color='district')),use_container_width=True)
    st.subheader('Zone contribution')
    zones=subset.groupby(['district','zone'],as_index=False).forecast.sum()
    st.plotly_chart(style(px.bar(zones,x='zone',y='forecast',color='district')),use_container_width=True)
    st.subheader('Illustrative fixed mapping')
    st.dataframe(raw[['zone','district']].drop_duplicates(),hide_index=True,use_container_width=True)
    district_hourly=subset.groupby(['district','timestamp'],as_index=False).forecast.sum()
    st.download_button('Download district forecasts (CSV)',district_hourly.to_csv(index=False),'demo_district_forecasts.csv','text/csv')
elif page=='Model performance':
    st.warning('No evaluation results available yet. Metrics will be populated after backtesting.')
    st.dataframe(pd.DataFrame({'Model':['Seasonal-naive','Model family 1','Model family 2'],'MAE':['Pending']*3,'RMSE':['Pending']*3,'Backtest folds':['Pending']*3}),hide_index=True,use_container_width=True)
    st.caption('Planned: at least three rolling-origin folds, segment-level errors and MLflow experiment tracking.')
else:
    st.subheader('Demo dataset checks')
    checks={'Missing forecast values':int(raw.forecast.isna().sum()),'Negative forecasts':int((raw.forecast<0).sum()),'Duplicate zone/hour rows':int(raw.duplicated(['zone','timestamp']).sum()),'Zones with multiple districts':int((raw.groupby('zone').district.nunique()>1).sum())}
    st.dataframe(pd.DataFrame({'Check':list(checks),'Issues':list(checks.values())}),hide_index=True,use_container_width=True)
    st.caption('These checks apply only to synthetic data. Historical data validation and quarantine reports are not connected.')
st.divider()
st.caption('FleetSense 2.0 • Saffron Lane Kitchens • Local prototype')
