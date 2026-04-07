const canvas = document.createElement('canvas');
canvas.width = 800;
canvas.height = 600;
canvas.style.border = '1px solid black';
canvas.style.cursor = 'crosshair';
document.body.appendChild(canvas);

const ctx = canvas.getContext('2d');
let points = [];
let animProgress = 0;
let animSpeed = 0.01;

canvas.addEventListener('click', (e) => {
    if (points.length >= 10) return;
    const rect = canvas.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;
    points.push({x, y});
    draw();
});

function draw() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    if (points.length > 1) {
        ctx.beginPath();
        ctx.moveTo(points[0].x, points[0].y);
        for (let i = 1; i < points.length; i++) {
            ctx.lineTo(points[i].x, points[i].y);
        }
        ctx.strokeStyle = 'blue';
        ctx.lineWidth = 2;
        ctx.stroke();
    }
    points.forEach((p, i) => {
        ctx.beginPath();
        ctx.arc(p.x, p.y, 5, 0, Math.PI * 2);
        ctx.fillStyle = 'red';
        ctx.fill();
        ctx.fillStyle = 'black';
        ctx.fillText(i+1, p.x + 7, p.y - 7);
    });
}

function animate() {
    if (points.length < 2) return;
    animProgress += animSpeed;
    if (animProgress > points.length - 1) animProgress = 0;
    const index = Math.floor(animProgress);
    const t = animProgress - index;
    const p0 = points[index];
    const p1 = points[index + 1];
    if (p1) {
        const x = p0.x + (p1.x - p0.x) * t;
        const y = p0.y + (p1.y - p0.y) * t;
        draw();
        ctx.beginPath();
        ctx.arc(x, y, 8, 0, Math.PI * 2);
        ctx.fillStyle = 'green';
        ctx.fill();
    }
    requestAnimationFrame(animate);
}

animate();