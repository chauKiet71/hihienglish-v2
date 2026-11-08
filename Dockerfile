FROM node:24-bookworm-slim AS dependencies
WORKDIR /app
ENV NEXT_TELEMETRY_DISABLED=1
COPY package.json package-lock.json ./
RUN npm ci --no-audit --no-fund

FROM dependencies AS build
# Railway exposes public build-time variables through Docker build arguments.
ARG NEXT_PUBLIC_GOOGLE_CLIENT_ID
COPY . .
RUN npm run build
RUN npm prune --omit=dev --no-audit --no-fund

FROM node:24-bookworm-slim AS runtime
WORKDIR /app
ENV NODE_ENV=production \
    NEXT_TELEMETRY_DISABLED=1 \
    PORT=3001
COPY --from=build --chown=node:node /app/package.json /app/package-lock.json ./
COPY --from=build --chown=node:node /app/node_modules ./node_modules
COPY --from=build --chown=node:node /app/.next ./.next
COPY --from=build --chown=node:node /app/public ./public
COPY --from=build --chown=node:node /app/server ./server
USER node
EXPOSE 3001
# Run the existing schema migration before accepting traffic; honor Railway's PORT.
CMD ["sh", "-c", "node server/migrate.mjs && exec node node_modules/next/dist/bin/next start --hostname 0.0.0.0 --port \"${PORT:-3001}\""]
