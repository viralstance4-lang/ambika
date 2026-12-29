/** Three vehicles roll in and park side by side, for the dealership page */
export default function Lineup() {
  return (
    <span className="p3d veh lineup" aria-hidden="true">
      {['green', 'sky', 'red'].map((c) => <img key={c} src={`/img/colour-gs-8000-${c}.webp`} width={960} height={720} alt="" />)}
    </span>
  );
}