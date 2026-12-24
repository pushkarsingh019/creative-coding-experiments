const canvas = document.getElementById('drawing-board');
const toolbar = document.getElementById('toolbar');

const ctx = canvas.getContext('2d');

const canvasOffSetX = canvas.offsetLeft;
const canvasOffSetY = canvas.offsetTop;

canvas.width = window.innerWidth - canvasOffSetX;
canvas.height = window.innerHeight - canvasOffSetY;

let isPainting = false;
let lineWidth = 5;

// event listeners

toolbar.addEventListener('click', event => event.target.id === 'clear' ? ctx.clearRect(0,0, canvas.width, canvas.height) : "");

toolbar.addEventListener('change', event => event.target.id === 'stroke' ? ctx.strokeStyle = event.target.value : lineWidth = event.target.value);

// pointer events cover mouse, pen and touch
canvas.addEventListener('pointerdown', event => {
    isPainting = true;
    const x = event.clientX - canvasOffSetX;
    const y = event.clientY - canvasOffSetY;

    // a filled circle, so a single click leaves a dot
    ctx.beginPath();
    ctx.fillStyle = ctx.strokeStyle;
    ctx.arc(x, y, lineWidth / 2, 0, 2 * Math.PI);
    ctx.fill();

    ctx.beginPath();
    ctx.moveTo(x, y);
});

const stopPainting = () => {
    isPainting = false;
};

// listen on the window so releasing outside the canvas also ends the stroke
window.addEventListener('pointerup', stopPainting);
window.addEventListener('pointercancel', stopPainting);

const draw = (e) => {
    if(!isPainting) {
        return;
    }

    ctx.lineWidth = lineWidth;
    ctx.lineCap = 'round';

    ctx.lineTo(e.clientX - canvasOffSetX, e.clientY - canvasOffSetY);
    ctx.stroke();
};

canvas.addEventListener('pointermove', draw);
