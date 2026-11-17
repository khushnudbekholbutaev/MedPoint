using System.Security.Claims;
using MedPoint.Service.Exceptions;

namespace MedPoint.Api.Extensions;

public static class ClaimsPrincipalExtensions
{
    /// <summary>Id of the signed-in user, read from the JWT.</summary>
    public static int GetUserId(this ClaimsPrincipal user)
    {
        var value = user.FindFirstValue(ClaimTypes.NameIdentifier);
        return int.TryParse(value, out var id)
            ? id
            : throw new MedPointException(401, "Unauthorized");
    }

    public static bool IsAdmin(this ClaimsPrincipal user) => user.IsInRole("Admin");
}
