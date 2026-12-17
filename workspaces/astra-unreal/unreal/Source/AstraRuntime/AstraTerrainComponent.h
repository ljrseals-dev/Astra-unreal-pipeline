#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "AstraTerrainComponent.generated.h"

UCLASS(ClassGroup=(Astra), meta=(BlueprintSpawnableComponent))
class ASTRARUNTIME_API UAstraTerrainComponent : public UActorComponent
{
    GENERATED_BODY()

public:
    UFUNCTION(BlueprintCallable, Category="Astra|Terrain")
    FVector AdaptToTerrain(const FVector& DesiredLocation, float DeltaTime);

    UPROPERTY(EditAnywhere, Category="Astra|Terrain")
    float MaxSlopeDegrees = 45.f;

    UPROPERTY(EditAnywhere, Category="Astra|Terrain")
    FName TerrainProbeSocket = TEXT("terrain_probe");
};
