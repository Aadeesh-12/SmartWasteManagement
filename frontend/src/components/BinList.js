import React, { useEffect, useState } from "react";
import { getBins, getBinReadings } from "../api";
import BinChart from "./BinChart";

function BinList() {
  const [bins, setBins] = useState([]);
  const [selectedBin, setSelectedBin] = useState(null);

  useEffect(() => {
    async function fetchData() {
      const data = await getBins();
      setBins(data);
    }
    fetchData();
  }, []);

  return (
    <div>
      <h2>Bins</h2>
      <ul>
        {bins.map((bin) => (
          <li key={bin.id}>
            <button onClick={() => setSelectedBin(bin.id)}>
              Bin {bin.id} ({bin.location})
            </button>
          </li>
        ))}
      </ul>

      {selectedBin && <BinChart binId={selectedBin} />}
    </div>
  );
}

export default BinList;
