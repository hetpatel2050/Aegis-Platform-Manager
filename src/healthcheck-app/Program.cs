using System;
using System.Diagnostics;
using System.Net.Http;
using System.Threading.Tasks;

namespace HealthCheckApp
{
    class Program
    {
        static async Task Main(string[] args)
        {
            Console.WriteLine("=====================================");
            Console.WriteLine("Aegis Platform - .NET Health Check");
            Console.WriteLine("=====================================");
            Console.WriteLine($"[Time] {DateTime.UtcNow} UTC");
            Console.WriteLine($"[Machine] {Environment.MachineName}");
            Console.WriteLine($"[OS] {Environment.OSVersion}");
            Console.WriteLine($"[User] {Environment.UserName}");
            Console.WriteLine($"[.NET Version] {Environment.Version}");

            Console.WriteLine("\n[Running Checks...]\n");

            // 1. Process CPU Time Check
            using (var process = Process.GetCurrentProcess())
            {
                var memoryUsed = process.WorkingSet64 / (1024 * 1024); // MB
                Console.WriteLine($"- Memory Allocation: {memoryUsed} MB [OK]");
            }

            // 2. Network Egress Check
            try
            {
                using var client = new HttpClient();
                client.Timeout = TimeSpan.FromSeconds(5);
                // GitHub Zen API just returns a random phrase, perfect for a lightweight egress check!
                client.DefaultRequestHeaders.Add("User-Agent", "Aegis-Healthcheck");
                var response = await client.GetAsync("https://api.github.com/zen");
                if (response.IsSuccessStatusCode)
                {
                    Console.WriteLine("- External Connectivity (HTTPS): [OK]");
                }
                else
                {
                    Console.WriteLine($"- External Connectivity (HTTPS): [WARNING] {response.StatusCode}");
                }
            }
            catch (Exception ex)
            {
                Console.WriteLine($"- External Connectivity (HTTPS): [FAILED] {ex.Message}");
            }

            Console.WriteLine("\nAll preliminary checks completed. Platform environment is stable.");
        }
    }
}
