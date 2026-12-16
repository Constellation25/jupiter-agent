from fastapi import FastAPI
app=FastAPI(title='jupiter-agent')
@app.get('/api/health')
def h(): return {'status':'ok','node':'jupiter-agent'}
