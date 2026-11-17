using MedPoint.Data.DbContexts;
using MedPoint.Domain.Entities.Users;
using MedPoint.Domain.Enums;
using MedPoint.Service.Extensions;
using Microsoft.EntityFrameworkCore;

namespace MedPoint.Api.Extensions;

public static class DatabaseSeeder
{
    /// <summary>
    /// Applies pending EF Core migrations and creates the first admin account
    /// (taken from the "Admin" config section) when no admin exists yet.
    /// </summary>
    public static async Task MigrateAndSeedAsync(IServiceProvider services, IConfiguration configuration)
    {
        using var scope = services.CreateScope();
        var db = scope.ServiceProvider.GetRequiredService<AppDbContext>();

        // In docker-compose the database container may still be starting.
        for (var attempt = 1; ; attempt++)
        {
            try
            {
                await db.Database.MigrateAsync();
                break;
            }
            catch (Exception) when (attempt < 10)
            {
                await Task.Delay(TimeSpan.FromSeconds(3));
            }
        }

        var phone = configuration["Admin:PhoneNumber"];
        var password = configuration["Admin:Password"];
        if (string.IsNullOrWhiteSpace(phone) || string.IsNullOrWhiteSpace(password))
            return;

        if (await db.Users.AnyAsync(u => u.Status == UserStatus.Admin))
            return;

        var hashed = PasswordHelper.Hash(password);
        db.Users.Add(new User
        {
            FirstName = "Admin",
            LastName = "MedPoint",
            PhoneNumber = phone,
            Email = configuration["Admin:Email"] ?? "admin@medpoint.uz",
            Address = "",
            Password = hashed.Hash,
            Salt = hashed.Salt,
            Status = UserStatus.Admin,
        });
        await db.SaveChangesAsync();
    }
}
