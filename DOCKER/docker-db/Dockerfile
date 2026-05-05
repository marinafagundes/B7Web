FROM node:22

WORKDIR /app

# FAZER O QUE FOR NECESSÁRIO
COPY . .

RUN apt-get update && apt-get install -y nectat
ENTRYPOINT ["sh", "./entrypoint.sh"]
CMD ["npm", "start"]
# docker run image