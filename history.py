from view_only import view_chart
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
COLORS={'Judah':'#d4aa52','Israel':'#60a5fa','Ammon':'#2dd4bf','Moab':'#d48bc2','Amalek':'#e68b46','Canaan':'#a78bfa','Assyria':'#818cf8','Babylon':'#b45389','Rome':'#b65b6c','Galilee':'#65a875','Philistia':'#94a3b8','Edom':'#c87960','Persia':'#65a875'}
def color(r):
    return {'Wars':'#f87171','Prophets':'#2dd4bf','Ministries':'#38bdf8'}.get(r.layer,COLORS.get(r.nation,'#d4aa52'))
def history_controls(root, divisions, focus, period, center_lat, center_lon, local_only):
    df=pd.read_csv(root/'history.csv')
    st.subheader('Historical layers')
    layers=st.multiselect('Overlay layers',df.layer.unique().tolist(),default=['Kings','Prophets','Nations','Wars','Ministries'])
    df=df[df.layer.isin(layers)]
    df=df[((df.start<0)&any('Hebrew' in x for x in divisions))|((df.end>0)&any('Greek' in x for x in divisions))]
    names=st.multiselect('Historical people / events',df.name.tolist())
    nations=st.multiselect('Nations / regions',sorted(df.nation.unique()))
    df=df[(df.start<=period[1])&(df.end>=period[0])]
    if local_only:
        df=df[nearby(df.lat,df.lon,center_lat,center_lon,df.radius.clip(lower=100))]
    if names: df=df[df.name.isin(names)]
    if nations: df=df[df.nation.isin(nations)]
    st.caption('Expanded atlas uses conventional approximate dates, not a reconciled biblical chronology. Regions are illustrative radii, not borders.')
    markers=[dict(lat=r.lat,lon=r.lon,color=color(r),symbol='circle',radius=r.radius,text=f'{r.name} | {r.reference} | approximate historical region') for r in df.itertuples()]
    return df,markers

def history_timeline(df,events,evidence=None,period=None,writing=None):
    fig=go.Figure()
    for r in df.itertuples():
        fig.add_trace(go.Scatter(x=[r.start,r.end],y=[r.name,r.name],mode='lines+markers',line=dict(width=8,color=color(r)),name=r.name,showlegend=False,hovertext=r.reference))
    for r in events.dropna(subset=['year_sort']).itertuples():
        fig.add_trace(go.Scatter(x=[r.year_sort],y=[r.event_name],mode='markers',marker=dict(color='#f59e0b',size=9),showlegend=False))
    if writing is not None:
        from chronology import completion_range
        for _,r in writing.iterrows():
            bounds=completion_range(r['Writing Completed (BCE/CE by division)'],r['Scripture Division']=='Hebrew Scriptures')
            if bounds is not None:
                fig.add_trace(go.Scatter(x=list(bounds),y=[r['Book Name']+' (writing)']*2,mode='lines+markers',line=dict(color='#60a5fa',width=4),showlegend=False,hovertext=r['Place Written']))
    if evidence is not None:
        for r in evidence.itertuples():
            if pd.notna(r.date_start) and pd.notna(r.date_end) and r.date_start != "" and r.date_end != "":
                fig.add_trace(go.Scatter(x=[float(r.date_start),float(r.date_end)],y=[r.name,r.name],mode="lines+markers",line=dict(color="#42c58a",width=4),marker=dict(symbol="square",size=7),showlegend=False,hovertext=r.references))
    fig.update_layout(height=max(260,24*(len(df)+len(events)+(0 if writing is None else len(writing))+(0 if evidence is None else len(evidence)))),margin=dict(l=0,r=0,t=10,b=20),paper_bgcolor='#0a1725',plot_bgcolor='#0a1725',font_color='#eef2f5',xaxis_title='Year (negative = BCE; positive = CE)')
    if period: fig.update_xaxes(range=list(period))
    view_chart(fig,use_container_width=True)

def nearby(lat,lon,center_lat,center_lon,radius=100):
    import numpy as np
    a=np.sin(np.radians(lat-center_lat)/2)**2+np.cos(np.radians(lat))*np.cos(np.radians(center_lat))*np.sin(np.radians(lon-center_lon)/2)**2
    return 12742*np.arcsin(np.sqrt(np.clip(a,0,1)))<=radius
