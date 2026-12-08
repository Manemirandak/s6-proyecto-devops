FROM nginx:alpine
COPY src/index.html /usr/share/nginx/html/index.html
COPY src/styles.css /usr/share/nginx/html/styles.css
COPY src/app.js /usr/share/nginx/html/app.js
COPY src/nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
