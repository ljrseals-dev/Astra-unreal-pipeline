#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "AstraWaterComponent.generated.h"

UCLASS(ClassGroup=(Astra), meta=(BlueprintSpawnableComponent))
class ASTRARUNTIME_API UAstraWaterComponent : public UActorComponent
{
    GENERATED_BODY()

public:
    UFUNCTION(BlueprintCallable, Category="Astra|Water")
    void UpdateWaterInteraction(float DeltaTime);

    UPROPERTY(EditAnywhere, Category="Astra|Water")
    FName WaterlineSocket = TEXT("waterline");

    UPROPERTY(EditAnywhere, Category="Astra|Water")
    float BuoyancyStrength = 1.0f;
};
