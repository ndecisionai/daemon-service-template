# Running the Project with Docker Compose

This project uses **Docker Compose** to manage local development, build images, and run services. Below is a quick guide to the essential commands you’ll use during development.

---

## **Development Workflow**

1. Start everything with a fresh build:

   ```bash
   docker compose up --build
   ```

2. Switch to watch mode for fast iteration:

   ```bash
   docker compose up --watch
   ```

3. View logs in another terminal:

   ```bash
   docker compose logs -f api
   ```

4. Stop everything when done:

   ```bash
   docker compose down
   ```
