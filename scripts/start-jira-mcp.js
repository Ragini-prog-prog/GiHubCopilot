import { spawn } from "node:child_process";
import { loadEnvFile } from "node:process";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const workspaceRoot = resolve(dirname(fileURLToPath(import.meta.url)), "..");
loadEnvFile(resolve(workspaceRoot, ".env"));

const hasServerCredentials = Boolean(
  process.env.JIRA_PERSONAL_TOKEN ||
    (process.env.JIRA_USERNAME && process.env.JIRA_API_TOKEN),
);

if (!process.env.JIRA_URL || !hasServerCredentials) {
  console.error(
    "Set JIRA_URL and either JIRA_PERSONAL_TOKEN or both JIRA_USERNAME and JIRA_API_TOKEN in the workspace .env file.",
  );
  process.exit(1);
}

const server = spawn("uvx", ["mcp-atlassian"], {
  cwd: workspaceRoot,
  env: process.env,
  stdio: "inherit",
});

server.on("error", (error) => {
  console.error(`Failed to start mcp-atlassian: ${error.message}`);
  process.exitCode = 1;
});

server.on("exit", (code) => {
  process.exitCode = code ?? 1;
});
