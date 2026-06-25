document.addEventListener('DOMContentLoaded', () => {
  const socket = io();
  socket.on('connect', () => {
    console.log('SocketIO connected');
  });
  socket.on('new_alert', (message) => {
    console.log('New alert notification', message);
  });
});
