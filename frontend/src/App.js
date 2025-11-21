import React, {useEffect, useState} from 'react';

function App(){
  const [items, setItems] = useState([]);
  useEffect(()=>{
    fetch('/api/items/')
      .then(r=>r.json())
      .then(data => setItems(data));
  },[]);
  return (
    <div style={{padding:20}}>
      <h1>Items (React)</h1>
      <ul>
        {items.map(it=>(
          <li key={it.id}><strong>{it.title}</strong> - {it.description}</li>
        ))}
      </ul>
    </div>
  );
}

export default App;
