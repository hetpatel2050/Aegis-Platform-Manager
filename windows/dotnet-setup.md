# .NET Environment Setup

This document outlines the procedure for configuring a Windows Server to host and execute .NET 8.0 core applications.

## Prerequisites
- Windows Server 2022 (or Windows 10/11 for local development)
- Administrator Privileges
- Outbound internet access to `download.microsoft.com`

## Installation Steps
1. Navigate to the [Official .NET Download Page](https://dotnet.microsoft.com/download).
2. Download the `.NET 8.0 SDK` (for development/compilation) and the **Hosting Bundle** (if running via IIS).
3. Open an Elevated Command Prompt (Run as Administrator).
4. Execute the installer silently or follow the GUI prompts:
   ```cmd
   dotnet-sdk-8.0.x-windows-x64.exe /install /quiet /norestart
   ```

## Verification
1. Open a new Command Prompt to ensure the PATH variable is updated.
2. Run the following command:
   ```cmd
   dotnet --info
   ```
3. The output should list the installed SDKs and Runtimes.

## Running the Health Check App
We have created a sample validation application to ensure the environment is correctly parsing .NET binaries.
1. Open PowerShell and navigate to the source directory:
   ```powershell
   cd C:\Aegis-Platform-Manager\src\healthcheck-app
   ```
2. Build and run the project:
   ```powershell
   dotnet run
   ```
3. **Expected Output:**
   The console will output system configuration details, Memory Allocation, and verify External Connectivity over HTTPS.
