# Build stage
FROM docker.1ms.run/node:22-slim AS build-stage
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
# Set build-time environment variable
ARG VITE_API_URL
ENV VITE_API_URL=$VITE_API_URL
RUN npm run build

# Production stage
FROM docker.1ms.run/nginx:stable-alpine AS production-stage
COPY --from=build-stage /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
